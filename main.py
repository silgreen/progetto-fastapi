from fastapi import FastAPI, HTTPException
from models import UtenteRequest, UtenteResponse

app = FastAPI(title="La mia prima API Python")

utenti_db : dict[int,dict] = {}
contatore_id = 0

@app.get("/")
def root():
    return {"messaggio":"API funzionante"}

@app.post("/utenti", response_model=UtenteResponse)
def crea_utente(utente : UtenteRequest):
    global contatore_id
    contatore_id += 1
    utenti_db[contatore_id] = utente.model_dump()
    return UtenteResponse(
        id=contatore_id,
        nome=utente.nome,
        messaggio=f"utente {utente.nome} inserito correttamente!"
    )

@app.get("/utenti/{id}", response_model=UtenteResponse)
def get_utente(id:int):
    if id not in utenti_db:
        raise HTTPException(status_code=404, detail="Utente non trovato!")
    u = utenti_db[id]
    return UtenteResponse(id=id,nome=u["nome"], messaggio="OK!")

@app.delete("/cancella/{id}")
def delete_utente(id:int):
    if id not in utenti_db:
        raise HTTPException(status_code=404,detail="Utente non trovato!")
    u=utenti_db.pop(id)
    return "Utente eliminato correttamente!"