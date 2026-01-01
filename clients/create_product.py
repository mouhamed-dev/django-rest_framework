import requests


endpoint = "http://127.0.0.1:8000/api/"

data = {
    "name": "Avocats",
    "price": "35.99",
    "description": "Fruits"
}

response = requests.get(endpoint)
print("Status Code:", response.status_code)
print("Response JSON:", response.json())