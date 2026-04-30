def run_spacex_custom_etl():
    # Requisito: 2+ Batches (Años 2023 y 2024)
    years = [2023, 2024]
    
    for yr in years:
        print(f"Iniciando batch SpaceX año: {yr}")
        data = extract_launches(yr)
        clean_data = transform_launches(data)
        load_to_mongodb(clean_data, "spacex_db", "launches")
    
    print("ETL de SpaceX completado exitosamente.")
    