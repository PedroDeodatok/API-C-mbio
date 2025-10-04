from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

class CambioRepository:
    def __init__(self, mongo_uri=None, db_name=None):
        self.mongo_uri = mongo_uri or MONGO_URI
        self.db_name = db_name or DB_NAME
        self.client = MongoClient(self.mongo_uri)
        self.db = self.client[self.db_name]
        self.collection = self.db["cambio"]

    def salvar(self, registros):
        docs = [r.to_dict() for r in registros]
        if not docs:
            return 0
        result = self.collection.insert_many(docs)
        return len(result.inserted_ids)

_repo = CambioRepository()

def salvar(registros):
    return _repo.salvar(registros)
