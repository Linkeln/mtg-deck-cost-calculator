import requests
my_headers = {
"User-Agent" : "MyAppTest228322",
"Accept" : "*/*"
}
response = requests.get("https://api.scryfall.com/cards/random", headers=my_headers)


print(response.status_code)
print(response.url)
print(response.headers["Content-Type"])
print(response.json()["name"])