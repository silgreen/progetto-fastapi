class UserRepository:
    def __init__(self):
        self._db: dict[int, dict] = {}
        self._counter: int = 0

    def save(self, utente: dict) -> int:
        self._counter += 1
        self._db[self._counter] = utente
        return self._counter

    def find_by_id(self, id: int) -> dict | None:
        return self._db.get(id)

    def delete_by_id(self, id: int) -> dict | None:
        return self._db.pop(id, None)

    def find_all(self) -> dict:
        return self._db