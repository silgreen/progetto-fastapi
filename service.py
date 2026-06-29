from repository import UserRepository
from models import UtenteRequest, UtenteResponse

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def crea_utente(self, utente: UtenteRequest) -> UtenteResponse:
        id = self.repo.save(utente.model_dump())
        return UtenteResponse(
            id=id,
            nome=utente.nome,
            età=utente.età,
            email=utente.email,
            messaggio=f"Utente {utente.nome} inserito correttamente!"
        )

    def get_utente(self, id: int) -> dict | None:
        return self.repo.find_by_id(id)

    def delete_utente(self, id: int) -> dict | None:
        return self.repo.delete_by_id(id)