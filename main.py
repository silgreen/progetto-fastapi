from fastapi import FastAPI, HTTPException
from models import UtenteRequest, UtenteResponse
from service import UserService

app = FastAPI(title="La mia prima API Python")
service = UserService()

@app.get("/")
def root():
    return {"messaggio": "API funzionante"}

@app.post("/utenti", response_model=UtenteResponse)
def crea_utente(utente: UtenteRequest):
    return service.crea_utente(utente)

@app.get("/utenti/{id}", response_model=UtenteResponse)
def get_utente(id: int):
    u = service.get_utente(id)
    if not u:
        raise HTTPException(status_code=404, detail="Utente non trovato!")
    return UtenteResponse(id=id, nome=u["nome"], età=u["età"], email=u["email"], messaggio="OK!")

@app.delete("/utenti/{id}")
def delete_utente(id: int):
    u = service.delete_utente(id)
    if not u:
        raise HTTPException(status_code=404, detail="Utente non trovato!")
    return {"messaggio": "Utente eliminato correttamente!"}