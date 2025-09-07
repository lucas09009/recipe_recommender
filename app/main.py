# import secrets
# import base64
# key = secrets.token_hex(32)
# print(key)
import requests

url = "http://127.0.0.1:5000/suggest"
data = {"prompt": "Donne-moi une idée de recette végétarienne"}

response = requests.post(url, json=data)
print(response.json())
