from pydantic import BaseModel

class UtenteRequest(BaseModel):
    nome:str
    email:str
    età:int

class UtenteResponse(BaseModel):
    id:int
    nome:str
    età:int
    messaggio:str

class ChatRequest(BaseModel):
    domanda:str

class ChatResponse(BaseModel):
    domanda:str
    risposta:str  