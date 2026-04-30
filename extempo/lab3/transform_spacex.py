def transform_launches(raw_launches):
    transformed = []
    for l in raw_launches:
        # 3 Transformaciones requeridas
        entry = {
            "id": l["id"],
            "mission_name": l["name"].upper(),               # 1. Normalización texto
            "success": l.get("success", False),
            "launch_year": l["date_utc"][:4],               # 2. Extracción de año
            "payload_count": len(l.get("payloads", [])),    # 3. Conteo de elementos
            "is_recent": int(l["date_utc"][:4]) > 2020      # Transformación extra
        }
        transformed.append(entry)
    return transformed
