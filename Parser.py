import requests
MyHeaders = {
"User-Agent": "MTGExampleApp/1.0",
"Accept": "json"
}
SearchAddress = "https://api.scryfall.com/cards/search?order=cmc&q=Night"
Something = requests.get(SearchAddress, headers=MyHeaders)

print(Something)