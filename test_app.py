from app import app


def test_inicio():
    cliente = app.test_client()
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert respuesta.json == {"mensaje": "Hola desde Flask en Docker"}


def test_salud():
    cliente = app.test_client()
    respuesta = cliente.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json == {"estado": "ok"}