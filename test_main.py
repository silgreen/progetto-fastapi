import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

# --- TEST ROOT ---
def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "messaggio" in response.json()

# --- TEST POST /utenti ---
def test_crea_utente(client):
    payload = {"nome": "Marco", "età": 30, "email": "marco@test.it"}
    response = client.post("/utenti", json=payload)
    assert response.status_code == 200
    assert response.json()["nome"] == "Marco"

def test_crea_utente_dati_mancanti(client):
    # manca email — Pydantic deve rifiutare
    payload = {"nome": "Marco"}
    response = client.post("/utenti", json=payload)
    assert response.status_code == 422

# --- TEST GET /utenti/{id} ---
def test_get_utente(client):
    # Prima crea l'utente, poi lo recupera
    payload = {"nome": "Luigi", "età": 25, "email": "luigi@test.it"}
    post = client.post("/utenti", json=payload)
    utente_id = post.json()["id"]

    response = client.get(f"/utenti/{utente_id}")
    assert response.status_code == 200
    assert response.json()["nome"] == "Luigi"

def test_get_utente_non_trovato(client):
    response = client.get("/utenti/9999")
    assert response.status_code == 404

# --- TEST DELETE /utenti/{id} ---
def test_delete_utente(client):
    # Prima crea, poi elimina
    payload = {"nome": "Anna", "età": 28, "email": "anna@test.it"}
    post = client.post("/utenti", json=payload)
    utente_id = post.json()["id"]

    response = client.delete(f"/cancella/{utente_id}")
    assert response.status_code == 200

def test_delete_utente_non_trovato(client):
    response = client.delete("/cancella/9999")
    assert response.status_code == 404