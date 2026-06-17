import requests
url="http://4.224.186.213/evaluation-service/register"
data={
    "email":"kiruthikamuthuselvan@gmail.com",
    "name":"Kiruthika V M",
    "mobileNo":"7395834352",
    "githubUsername":"KiruthikaVM2005",
    "rollNo": "12949",
    "accessCode": "juFphv"
}

response = requests.post(url, json=data)
print(response.status_code)
print(response.text)
