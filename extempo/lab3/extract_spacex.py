import requests

def extract_launches(year):
    url = f"https://api.spacexdata.com/v4/launches"
    response = requests.get(url)
    all_launches = response.json()
    # Filtrar por año para simular batches
    return [l for l in all_launches if str(l['date_utc']).startswith(str(year))]
