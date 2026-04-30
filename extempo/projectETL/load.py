from pymongo import MongoClient
from datetime import datetime

def get_collection(collection_name):
    client = MongoClient("mongodb://localhost:27017/")
    db = client["nasa_etl_db"]
    return db[collection_name]

def load_raw(data):
    """Guarda los datos tal cual vienen de la API."""
    col = get_collection("raw_nasa")
    for record in data:
        # Añadimos marca de tiempo de ingesta sin tocar el cuerpo original
        record['ingested_at'] = datetime.now().isoformat()
        col.update_one({'date': record['date']}, {'$set': record}, upsert=True)
    print(f"✅ {len(data)} registros cargados en RAW.")

def load_clean(data):
    """Guarda los datos transformados."""
    col = get_collection("clean_nasa")
    for record in data:
        col.update_one({'id_fecha': record['id_fecha']}, {'$set': record}, upsert=True)
    print(f"✨ {len(data)} registros cargados en CLEAN.")
    