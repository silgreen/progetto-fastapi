from fastapi import FastAPI, HTTPException
from models import UtenteRequest, UtenteResponse, ChatRequest, ChatResponse
from service import UserService
from ai_service import AIService

app = FastAPI(title="La mia prima API Python")
service = UserService()
ai_service = AIService()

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

@app.post("/ai/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    risposta = ai_service.rispondi(request.domanda)
    return ChatResponse(
        domanda=request.domanda,
        risposta=risposta
    )