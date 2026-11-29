import os
import unittest

os.environ['AGENDA_DATABASE_URL'] = 'sqlite://'
from app import app, db, Cliente, Profissional, Procedimento


class AgendaEsteticaTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        with app.app_context():
            db.drop_all()
            db.create_all()
        self.client = app.test_client()
        self._seed()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def _seed(self):
        with app.app_context():
            c = Cliente(nome="Cliente Teste", telefone="49999990000")
            p = Profissional(nome="Profissional Teste", especialidade="Facial")
            s = Procedimento(nome="Procedimento Teste", duracao_minutos=60, valor=100)
            db.session.add_all([c, p, s])
            db.session.commit()

    def test_listar_clientes(self):
        response = self.client.get("/api/clientes")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json[0]["nome"], "Cliente Teste")

    def test_criar_agendamento(self):
        response = self.client.post("/api/agendamentos", json={
            "cliente_id": 1, "profissional_id": 1, "procedimento_id": 1,
            "data": "2026-12-01", "horario": "09:00"
        })
        self.assertEqual(response.status_code, 201)

    def test_permitir_horarios_sobrepostos(self):
        payload = {
            "cliente_id": 1,
            "profissional_id": 1,
            "procedimento_id": 1,
            "data": "2026-12-01",
            "horario": "09:00"
        }
        primeiro = self.client.post("/api/agendamentos", json=payload)
        self.assertEqual(primeiro.status_code, 201)

        payload["horario"] = "09:30"
        segundo = self.client.post("/api/agendamentos", json=payload)
        self.assertEqual(segundo.status_code, 201)

    def test_validar_cliente_obrigatorio(self):
        response = self.client.post("/api/clientes", json={"telefone": "49999990000"})
        self.assertEqual(response.status_code, 400)

    def test_nao_excluir_cliente_com_agendamento(self):
        self.client.post("/api/agendamentos", json={
            "cliente_id": 1, "profissional_id": 1, "procedimento_id": 1,
            "data": "2026-12-01", "horario": "09:00"
        })
        self.assertEqual(self.client.delete("/api/clientes/1").status_code, 409)


if __name__ == "__main__":
    unittest.main()