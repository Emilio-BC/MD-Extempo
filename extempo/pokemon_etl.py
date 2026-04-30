import requests
import json
from datetime import datetime

def run_etl(pokemon_name):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        # --- Transformación ---
        transformed_data = {
            "name": data["name"],
            "id": data["id"],
            # 1. Comprehension list para moves
            "moves": [move["move"]["name"] for move in data["moves"]],
            # 2. Comprehension list para held items names
            "held_items_names": [item["item"]["name"] for item in data["held_items"]],
            # 3. Key para contar held items
            "held_items_count": len(data["held_items"]),
            # 4. Key para timestamp
            "timestamp": datetime.now().isoformat()
        }
        
        # --- Loading (Carga a JSON) ---
        file_name = f"{pokemon_name}_data.json"
        with open(file_name, "w") as f:
            json.dump(transformed_data, f, indent=4)
        
        print(f"Archivo {file_name} generado con éxito.")
    else:
        print("Error al consultar la API")

if __name__ == "__main__":
    run_etl("charizard")