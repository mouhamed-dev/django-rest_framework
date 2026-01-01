import requests


endpoint = "http://127.0.0.1:8000/api/?q=mouhamed"

response = requests.get(endpoint)
print("Status Code:", response.status_code)
print("Response:", response.json())
