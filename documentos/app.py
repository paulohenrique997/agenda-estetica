from datetime import datetime
from pathlib import Path
import os

from flask import Flask, jsonify, request, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "agenda_estetica.db"

app = Flask(__name__, template_folder="templates")
app.config.update(
    SQLALCHEMY_DATABASE_URI=os.environ.get("AGENDA_DATABASE_URL", f"sqlite:///{DB_PATH.as_posix()}"),
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    JSON_SORT_KEYS=False,
)
db = SQLAlchemy(app)


class Cliente(db.Model):
    __tablename__ = "clientes"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(120), unique=True)


class Profissional(db.Model):
    __tablename__ = "profissionais"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    especialidade = db.Column(db.String(120))
    telefone = db.Column(db.String(30))
    ativo = db.Column(db.Boolean, default=True, nullable=False)


class Procedimento(db.Model):
    __tablename__ = "procedimentos"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text)
    duracao_minutos = db.Column(db.Integer, nullable=False)
    horario_fixo = db.Column(db.String(5), nullable=True)
    valor = db.Column(db.Float, nullable=False, default=0)
    ativo = db.Column(db.Boolean, default=True, nullable=False)


class Agendamento(db.Model):
    __tablename__ = "agendamentos"
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    profissional_id = db.Column(db.Integer, db.ForeignKey("profissionais.id"), nullable=False)
    procedimento_id = db.Column(db.Integer, db.ForeignKey("procedimentos.id"), nullable=False)
    data = db.Column(db.String(10), nullable=False)
    horario = db.Column(db.String(5), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Agendado")
    observacoes = db.Column(db.Text)


def response_error(message, code=400):
    return jsonify({"sucesso": False, "mensagem": message}), code


def payload():
    return request.get_json(silent=True) or {}


def required_text(data, field):
    value = data.get(field)
    return value.strip() if isinstance(value, str) and value.strip() else None


def serialize(record):
    return {column.name: getattr(record, column.name)
            for column in record.__table__.columns}


def parse_date_time(date_value, time_value):
    try:
        return datetime.strptime(f"{date_value} {time_value}", "%Y-%m-%d %H:%M")
    except (TypeError, ValueError):
        return None


def commit_or_conflict():
    try:
        db.session.commit()
        return None
    except Exception:
        db.session.rollback()
        return response_error("Não foi possível salvar. Verifique os dados informados.", 409)


def resource_routes(model, label, fields, required):
    # Rotas CRUD genéricas registradas para cada entidade.
    endpoint = label.lower()
    def list_items():
        return jsonify([serialize(x) for x in model.query.order_by(model.id.desc()).all()])
    def create_item():
        data = payload()
        values = {}
        for field in required:
            value = required_text(data, field)
            if not value:
                return response_error(f"O campo {field} é obrigatório.")
            values[field] = value
        for field in fields:
            if field not in values and field in data:
                values[field] = data[field]
        if model is Procedimento:
            try:
                values["duracao_minutos"] = int(data.get("duracao_minutos", 0))
                values["valor"] = float(data.get("valor", 0))
                horario_fixo = (data.get("horario_fixo") or "").strip()
                if horario_fixo:
                    datetime.strptime(horario_fixo, "%H:%M")
                values["horario_fixo"] = horario_fixo or None
            except (TypeError, ValueError):
                return response_error("Duração, valor ou horário fixo inválido.")
            if values["duracao_minutos"] <= 0 or values["valor"] < 0:
                return response_error("Informe duração positiva e valor igual ou maior que zero.")
        item = model(**values)
        db.session.add(item)
        error = commit_or_conflict()
        if error:
            return error
        return jsonify({"sucesso": True, endpoint[:-1] if endpoint.endswith("s") else endpoint:
                        serialize(item)}), 201
    def update_item(item_id):
        item = db.session.get(model, item_id)
        if not item:
            return response_error(f"{label[:-1]} não encontrado.", 404)
        data = payload()
        for field in fields:
            if field in data:
                value = data[field]
                if field in required and (not isinstance(value, str) or not value.strip()):
                    return response_error(f"O campo {field} não pode ficar vazio.")
                setattr(item, field, value.strip() if isinstance(value, str) else value)
        if model is Procedimento:
            try:
                if "duracao_minutos" in data:
                    item.duracao_minutos = int(data["duracao_minutos"])
                if "valor" in data:
                    item.valor = float(data["valor"])
                if "horario_fixo" in data:
                    horario_fixo = (data.get("horario_fixo") or "").strip()
                    if horario_fixo:
                        datetime.strptime(horario_fixo, "%H:%M")
                    item.horario_fixo = horario_fixo or None
            except (TypeError, ValueError):
                return response_error("Duração, valor ou horário fixo inválido.")
            if item.duracao_minutos <= 0 or item.valor < 0:
                return response_error("Duração deve ser positiva e valor não pode ser negativo.")
        error = commit_or_conflict()
        if error:
            return error
        return jsonify({"sucesso": True, "registro": serialize(item)})
    def delete_item(item_id):
        item = db.session.get(model, item_id)
        if not item:
            return response_error(f"{label[:-1]} não encontrado.", 404)
        # Não remove registros referenciados por agendamentos.
        fk = {"clientes": "cliente_id", "profissionais": "profissional_id",
              "procedimentos": "procedimento_id"}[model.__tablename__]
        if Agendamento.query.filter(getattr(Agendamento, fk) == item_id).first():
            return response_error("Registro possui agendamentos vinculados e não pode ser excluído.", 409)
        db.session.delete(item)
        error = commit_or_conflict()
        return error or jsonify({"sucesso": True, "mensagem": "Registro excluído."})
    app.add_url_rule(f"/api/{endpoint}", f"list_{endpoint}", list_items, methods=["GET"])
    app.add_url_rule(f"/api/{endpoint}", f"create_{endpoint}", create_item, methods=["POST"])
    app.add_url_rule(f"/api/{endpoint}/<int:item_id>", f"update_{endpoint}", update_item, methods=["PATCH"])
    app.add_url_rule(f"/api/{endpoint}/<int:item_id>", f"delete_{endpoint}", delete_item, methods=["DELETE"])


resource_routes(Cliente, "clientes", ["nome", "telefone", "email"], ["nome", "telefone"])
resource_routes(Profissional, "profissionais", ["nome", "especialidade", "telefone", "ativo"], ["nome"])
resource_routes(Procedimento, "procedimentos",
                ["nome", "descricao", "duracao_minutos", "horario_fixo", "valor", "ativo"], ["nome"])


@app.get("/")
def inicio():
    return render_template("index.html")


@app.get("/api/agendamentos")
def listar_agendamentos():
    query = Agendamento.query
    for field in ("data", "status", "cliente_id", "profissional_id"):
        value = request.args.get(field)
        if value:
            query = query.filter(getattr(Agendamento, field) == value)
    return jsonify([serialize(x) for x in query.order_by(
        Agendamento.data, Agendamento.horario).all()])


def validate_references(data):
    try:
        ids = {key: int(data[key]) for key in
               ("cliente_id", "profissional_id", "procedimento_id")}
    except (KeyError, TypeError, ValueError):
        return None, response_error("Informe IDs válidos de cliente, profissional e procedimento.")
    for model, key, title in ((Cliente, "cliente_id", "Cliente"),
                              (Profissional, "profissional_id", "Profissional"),
                              (Procedimento, "procedimento_id", "Procedimento")):
        record = db.session.get(model, ids[key])
        if not record:
            return None, response_error(f"{title} não encontrado.", 404)
        if hasattr(record, "ativo") and not record.ativo:
            return None, response_error(f"{title} está inativo.")
    return ids, None


@app.post("/api/agendamentos")
def criar_agendamento():
    data = payload()
    ids, error = validate_references(data)
    if error:
        return error
    date_value, time_value = data.get("data"), data.get("horario")
    if not parse_date_time(date_value, time_value):
        return response_error("Data ou horário inválido. Use AAAA-MM-DD e HH:MM.")
    item = Agendamento(**ids, data=date_value, horario=time_value,
                       observacoes=(data.get("observacoes") or "").strip())
    db.session.add(item)
    error = commit_or_conflict()
    if error:
        return error
    return jsonify({"sucesso": True, "agendamento": serialize(item)}), 201


@app.patch("/api/agendamentos/<int:item_id>")
def atualizar_agendamento(item_id):
    item = db.session.get(Agendamento, item_id)
    if not item:
        return response_error("Agendamento não encontrado.", 404)
    data = payload()
    if "status" in data:
        if data["status"] not in ("Agendado", "Concluído", "Cancelado"):
            return response_error("Status inválido.")
        item.status = data["status"]
    for field in ("data", "horario"):
        if field in data:
            setattr(item, field, data[field])
    if not parse_date_time(item.data, item.horario):
        db.session.rollback()
        return response_error("Data ou horário inválido. Use AAAA-MM-DD e HH:MM.")
    error = commit_or_conflict()
    return error or jsonify({"sucesso": True, "agendamento": serialize(item)})


@app.delete("/api/agendamentos/<int:item_id>")
def excluir_agendamento(item_id):
    item = db.session.get(Agendamento, item_id)
    if not item:
        return response_error("Agendamento não encontrado.", 404)
    db.session.delete(item)
    error = commit_or_conflict()
    return error or jsonify({"sucesso": True, "mensagem": "Agendamento removido."})


@app.get("/api/historico/<int:cliente_id>")
def historico_cliente(cliente_id):
    if not db.session.get(Cliente, cliente_id):
        return response_error("Cliente não encontrado.", 404)
    registros = Agendamento.query.filter_by(cliente_id=cliente_id).order_by(
        Agendamento.data.desc(), Agendamento.horario.desc()).all()
    return jsonify([serialize(x) for x in registros])


@app.errorhandler(404)
def not_found(_error):
    return response_error("Rota ou recurso não encontrado.", 404)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Migra bancos antigos removendo a restrição de horário único sem perder agendamentos.
        if db.engine.dialect.name == "sqlite":
            with db.engine.connect() as connection:
                connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
                connection.commit()
                table_sql = connection.execute(text(
                    "SELECT sql FROM sqlite_master WHERE type='table' AND name='agendamentos'"
                )).scalar()
                if table_sql and "uq_profissional_data_horario" in table_sql:
                    connection.exec_driver_sql("""
                        CREATE TABLE agendamentos_nova (
                            id INTEGER NOT NULL PRIMARY KEY,
                            cliente_id INTEGER NOT NULL REFERENCES clientes (id),
                            profissional_id INTEGER NOT NULL REFERENCES profissionais (id),
                            procedimento_id INTEGER NOT NULL REFERENCES procedimentos (id),
                            data VARCHAR(10) NOT NULL,
                            horario VARCHAR(5) NOT NULL,
                            status VARCHAR(20) NOT NULL,
                            observacoes TEXT
                        )
                    """)
                    connection.exec_driver_sql("""
                        INSERT INTO agendamentos_nova
                        (id, cliente_id, profissional_id, procedimento_id, data, horario, status, observacoes)
                        SELECT id, cliente_id, profissional_id, procedimento_id, data, horario, status, observacoes
                        FROM agendamentos
                    """)
                    connection.exec_driver_sql("DROP TABLE agendamentos")
                    connection.exec_driver_sql("ALTER TABLE agendamentos_nova RENAME TO agendamentos")
                    connection.commit()
                connection.exec_driver_sql("PRAGMA foreign_keys=ON")
                connection.commit()
        # Migração simples para bancos locais criados antes do horário fixo.
        columns = {column["name"] for column in inspect(db.engine).get_columns("procedimentos")}
        if "horario_fixo" not in columns:
            with db.engine.begin() as connection:
                connection.execute(text("ALTER TABLE procedimentos ADD COLUMN horario_fixo VARCHAR(5)"))
    debug_mode = os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true", "yes")
    app.run(debug=debug_mode)
