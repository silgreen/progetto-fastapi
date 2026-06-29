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
