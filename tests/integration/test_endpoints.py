import pytest
from app.main import create_app

@pytest.fixture()
def client():
    app = create_app()
    app.testing = True
    return app.test_client()

def test_formatado_endpoint(client, monkeypatch):
    # monkeypatch para não depender da ViaCEP nos testes de integração
    def fake_formatar(cep: str):
        return "Praça da Sé, Sé - São Paulo/SP"
    import app.api.routes as routes
    monkeypatch.setattr(routes, "formatar_endereco_completo", fake_formatar)

    resp = client.get("/cep/01001000/formatado")
    assert resp.status_code == 200
    assert "endereco" in resp.get_json()
