import requests

my_headers = {
"User-Agent" : "MyDeckCostCalculator_1.0",
"Accept" : "*/*",
"Content-Type" : "application/json"
}




def read_decklist(f) -> dict:
    target_decklist ={}
    for line in f:       
        if line[0].isdigit():
            line=line.rstrip()

            card_name = line.split(maxsplit=1)[1]
            card_amount = int(line.split(maxsplit=1)[0])
            target_decklist.update({card_name : card_amount + target_decklist.get(card_name, 0)}) #правильнее сделать как здесь или завести еще один массив?

    return target_decklist



def compare_decklist(collection_list: dict, target_decklist:dict) -> dict:
    result_decklist = {}
    for card in target_decklist:
        
        result_decklist.update({card : target_decklist[card] - collection_list.get(card, 0)})

        if result_decklist[card] < 0:
            result_decklist[card] = 0
        
    return result_decklist



def calculate_price(source_remaining_cards: dict) -> dict:
    result_decklist = {}
    my_params = {"identifiers" : []}
    for card in source_remaining_cards:
        my_params["identifiers"].append({"name" : card})

    
    my_responce = requests.post("https://api.scryfall.com/cards/collection", headers=my_headers, json=my_params, timeout=10)

    for card in my_responce.json()["data"]:
        if card["prices"]["eur"] != None:
            result_decklist.update({card["name"] : float(card["prices"]["eur"])})
        elif card["prices"]["usd"] != None:
            result_decklist.update({card["name"] : float(card["prices"]["usd"])})
        else:
            result_decklist.update({card["name"] : 0})
        
    return result_decklist

def combine_total_result(remaining_cards_list: dict, price_list: dict):
    result_deck_price_list = {}
    
    for card in remaining_cards_list:
        result_deck_price_list.update({card: [remaining_cards_list[card], price_list[card]]})

    return result_deck_price_list

def recursuve_subtraction(total_calcucated_result, index = -1):
    if total_calcucated_result[index][1][0] == 0:
        recursuve_subtraction(total_calcucated_result, index - 1)
    else:
        total_calcucated_result[index][1][0] -= 1
    return 0

def calculate_total_price(result_deck_price_list: dict, proxy_limit: int):
    total_calculated_result = sorted(result_deck_price_list.items(), key=lambda item: item[1][1])

    for i in range(proxy_limit):
        recursuve_subtraction(total_calculated_result)
    # print(total_calculated_result[1])


    return total_calculated_result
the_deck = {}
with open("RedAggro.txt", "r", encoding="utf-8") as f:
    the_deck = read_decklist(f)

the_collection = {}
with open("MyCollection.txt", "r", encoding="utf-8") as f:
    the_collection = read_decklist(f)

# print(the_deck)
remaining_cards = compare_decklist(the_collection, the_deck)

# test_price = {"something" : {"amount" : 4, "price" : 10}}
test_result = calculate_price(the_deck)

# print(test_result)
# print(remaining_cards)
# print()

all_cards_with_prices = combine_total_result(remaining_cards, test_result)
final_result = calculate_total_price(all_cards_with_prices, 0)

summ = 0
for card in final_result:
    print(card[1][0], card[1][1])
    summ += (card[1][0] * card[1][1])

print(summ)


