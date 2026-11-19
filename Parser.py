import requests



MyHeaders = {
"User-Agent": "MTGExampleApp/1.0",
"Accept": "JSON"
}

SearchAddress = "https://api.scryfall.com/cards/search?order=cmc&q=Night"

Something = requests.get(SearchAddress, headers=MyHeaders)
Something.json()


for name in Something:
    print (name['name'])