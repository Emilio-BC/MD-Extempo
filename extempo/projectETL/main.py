from extract import extract_nasa_data
from transform import transform_data
from load import load_raw, load_clean

def run_pipeline():
    # Definición de 2 Batches (Enero y Febrero 2026)
    batches = [
        ("2026-01-01", "2026-01-05"),
        ("2026-02-01", "2026-02-05")
    ]
    
    total_raw = 0
    total_clean = 0

    for start, end in batches:
        print(f"\n--- Ejecutando Batch: {start} a {end} ---")
        
        # Flujo: Extract -> Load Raw -> Transform -> Load Clean
        raw_data = extract_nasa_data(start, end)
        if raw_data:
            load_raw(raw_data)
            
            clean_data = transform_data(raw_data)
            load_clean(clean_data)
            
            total_raw += len(raw_data)
            total_clean += len(clean_data)

    print("\n" + "="*30)
    print("RESUMEN DEL PIPELINE")
    print(f"Total registros RAW: {total_raw}")
    print(f"Total registros CLEAN: {total_clean}")
    print("="*30)

if __name__ == "__main__":
    run_pipeline()
    