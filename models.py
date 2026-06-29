from dataclasses import dataclass
from pydantic import BaseModel

class UtenteRequest(BaseModel):
    nome:str
    email:str

class UtenteResponse(BaseModel):
    id:int
    nome:str
    messaggio:str
