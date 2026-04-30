from datetime import datetime

def transform_data(raw_records):
    clean_records = []
    for item in raw_records:
        # 1. Limpieza/Estandarización: Títulos en mayúsculas y manejo de nulos
        title_clean = item.get("title", "UNTITLED").upper()
        
        # 2. Campo derivado: ID único basado en fecha y versión corta de la explicación
        id_fecha = f"NASA-{item['date']}"
        short_desc = item.get("explanation", "")[:50] + "..."
        
        # 3. Metadatos: processed_at + source
        clean_entry = {
            "id_fecha": id_fecha,
            "titulo": title_clean,
            "url_imagen": item.get("url"),
            "resumen": short_desc,
            "fecha_original": item["date"],
            "metadata": {
                "processed_at": datetime.now().isoformat(),
                "source": "NASA Planetary API"
            }
        }
        clean_records.append(clean_entry)
    return clean_records