import requests

url = "http://4.224.186.213/evaluation-service/auth"

data = {
    "email": "kiruthikamuthuselvan@gmail.com",
    "name": "Kiruthika V M",
    "rollNo": "12949",
    "accessCode": "juFphv",
    "clientID": "45b66432-5c48-4dcd-b2fb-dfcc42e887df",
    "clientSecret": "YWkfkGuJgVQNytHF"
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.text)