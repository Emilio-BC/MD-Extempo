import requests

def extract_nasa_data(start_date, end_date):
    # Usamos DEMO_KEY para facilidad, en prod se usa una API_KEY real
    url = f"https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY&start_date={start_date}&end_date={end_date}"
    response = requests.get(url)
    return response.json() if response.status_code == 200 else []
