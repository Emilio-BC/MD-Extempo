import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def load_to_mongodb(data, db_name, collection_name):
    # TODO 1: Building the MongoDB URI
    uri = "mongodb://localhost:27017/" 
    client = None

    try:
        # TODO 2: Creating a MongoClient
        client = MongoClient(uri)
        
        # TODO 3: Pinging to test connection
        client.admin.command('ping')
        print("Conexión exitosa a MongoDB")

        # TODO 4: Selecting the database and collection
        db = client[db_name]
        collection = db[collection_name]

        # TODO 5: Upserting documents
        for record in data:
            collection.update_one(
                {'id': record['id']}, # Filtro por ID único
                {'$set': record},     # Datos a insertar/actualizar
                upsert=True
            )

        # TODO 6: Counting results
        count = collection.count_documents({})
        print(f"Total de documentos en {collection_name}: {count}")

    except ConnectionFailure:
        print("Error: No se pudo conectar a MongoDB")
    finally:
        # TODO 7: Closing the connection
        if client:
            client.close()
            print("Conexión a MongoDB cerrada.")
            