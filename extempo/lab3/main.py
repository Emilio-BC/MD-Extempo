from datetime import datetime, timedelta
# Importar extract, transform, load (asumiendo que existen)

def run_earthquake_pipeline():
    # TODO 1: Calculating the date range (Ej: últimos 2 días)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=2)

    # TODO 2: Computing batch windows (Ej: batches de 24h)
    batches = [
        (start_date, start_date + timedelta(days=1)),
        (start_date + timedelta(days=1), end_date)
    ]

    total_processed = 0
    for i, (b_start, b_end) in enumerate(batches):
        print(f"--- Procesando Batch {i+1} ---")
        # TODO 3: Extract -> Transform -> Load
        raw_data = extract_earthquakes(b_start, b_end)
        clean_data = transform_earthquakes(raw_data)
        load_to_mongodb(clean_data, "earthquake_db", "quakes")
        
        total_processed += len(clean_data)

    # TODO 4: Final summary
    print(f"\nPipeline Finalizado. Total registros procesados: {total_processed}")
    