import requests
MyHeaders = {
"User-Agent" : "MyAppTest228322",
"Accept" : "*/*"
}
SearchAddress = "https://api.scryfall.com/cards/search?order=cmc&q=night"
Something12 = requests.get(SearchAddress, headers=MyHeaders)


#for card in Something12.json()["data"]:
#    print(card["name"])

#print(Something12.json()["data"][1])
mox = requests.get("https://moxfield.com/decks/54nkw8veo0mwJ9b7YtwKuQ")
print(mox.text)