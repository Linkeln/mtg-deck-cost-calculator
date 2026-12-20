import requests
import streamlit as st
from itertools import islice
import time
my_headers = {
"User-Agent" : "MyDeckCostCalculator_1.0",
"Accept" : "*/*",
"Content-Type" : "application/json"
}




def read_decklist(f) -> dict:
    target_decklist ={}

    
    f = f.splitlines(True)
    
    for line in f:       
        if line[0].isdigit():
            line=line.rstrip()
            line=line.split(" //", 1)[0]
            
            card_amount, card_name = line.split(maxsplit=1)
            target_decklist.update({card_name : int(int(card_amount) + target_decklist.get(card_name, 0))}) #правильнее сделать как здесь или завести еще один массив?
    
    return target_decklist



def compare_decklist(collection_list: dict, target_decklist:dict) -> dict:
    result_decklist = {}
    matched_cards = {}
    
    for card in target_decklist:
        
        result_decklist.update({card : target_decklist[card] - collection_list.get(card, 0)})

        if result_decklist[card] < 0:
            result_decklist[card] = 0


        if min(collection_list.get(card, 0), target_decklist[card]) != 0:
            matched_cards.update({card : min(collection_list.get(card, 0), target_decklist[card])})
        

    return result_decklist, matched_cards



def calculate_price(source_remaining_cards: dict) -> dict:
    result_decklist = {}
    my_params = {"identifiers" : []}
    for card in source_remaining_cards:
        my_params["identifiers"].append({"name" : card})
    part_one = {"identifiers" : my_params["identifiers"][:75]}

    
    my_responce = requests.post("https://api.scryfall.com/cards/collection", headers=my_headers, json=part_one, timeout=10).json()


    if my_params["identifiers"][75:]:
        part_two = {"identifiers" : my_params["identifiers"][75:]}
        my_responce["data"].extend(requests.post("https://api.scryfall.com/cards/collection", headers=my_headers, json=part_two, timeout=10).json()["data"])
    



    # st.write(my_responce)
    for card in my_responce["data"]:
        if card["prices"]["eur"] != None:
            result_decklist.update({card["name"].split(' //', 1)[0] : float(card["prices"]["eur"])})
        elif card["prices"]["usd"] != None:
            result_decklist.update({card["name"].split(' //', 1)[0] : float(card["prices"]["usd"])})
        else:
            # 
            missing_price_card_name = card["name"]
            missing_price_params = {
                "q" : missing_price_card_name + " game:paper prefer:eur-low"
            }
            missing_price_request = requests.get("https://api.scryfall.com/cards/search", headers=my_headers, params=missing_price_params).json()
            
            if missing_price_request["data"][0]["prices"]["eur"] != None:
                result_decklist.update({missing_price_card_name.split(' //', 1)[0] : float(missing_price_request["data"][0]["prices"]["eur"])})
            elif missing_price_request["data"][0]["prices"]["eur_foil"] != None:
                result_decklist.update({missing_price_card_name.split(' //', 1)[0] : float(missing_price_request["data"][0]["prices"]["eur_foil"])})
            elif missing_price_request["data"][0]["prices"]["usd"] != None:
                result_decklist.update({missing_price_card_name.split(' //', 1)[0] : float(missing_price_request["data"][0]["prices"]["usd"])})
            elif missing_price_request["data"][0]["prices"]["usd_foil"] != None:
                result_decklist.update({missing_price_card_name.split(' //', 1)[0] : float(missing_price_request["data"][0]["prices"]["usd_foil"])})
            else:
                result_decklist.update({card["name"].split(' //', 1)[0] : 0})
            time.sleep(0.1)
    
    return result_decklist

def combine_total_result(remaining_cards_list: dict, price_list: dict):
    result_deck_price_list = {}
    print(remaining_cards_list)
    print(price_list)
    for card in remaining_cards_list:
        result_deck_price_list.update({card: [remaining_cards_list[card], price_list[card]]})

    return result_deck_price_list

def recursuve_subtraction(total_calcucated_result, proxy_cards = {}, index = -1):
    
    if total_calcucated_result[index][1][0] == 0:
        recursuve_subtraction(total_calcucated_result, proxy_cards=proxy_cards, index=index - 1)
    else:
        total_calcucated_result[index][1][0] -= 1
        proxy_cards.update({total_calcucated_result[index][0] : proxy_cards.get(total_calcucated_result[index][0], 0) + 1})
        
    return proxy_cards

def calculate_total_price(result_deck_price_list: dict, proxy_limit: int):
    total_calculated_result = sorted(result_deck_price_list.items(), key=lambda item: item[1][1])
    proxy_cards = {}
    for i in range(proxy_limit):       
        try:
            proxy_cards = recursuve_subtraction(total_calculated_result, proxy_cards)
        except IndexError:
            break
    
    


    return total_calculated_result, proxy_cards

def check_for_bullshit_not_found_cards(target_decklist: dict):

    my_headers = {
    "User-Agent" : "MyDeckCostCalculator_1.0",
    "Accept" : "*/*",
    "Content-Type" : "application/json"
    }

    test_post_request_info = {"identifiers" : []}
    for card in target_decklist:
        test_post_request_info["identifiers"].append({"name" : card})
    part_one = {"identifiers" : test_post_request_info["identifiers"][:75]}
    result_request = requests.post("https://api.scryfall.com/cards/collection", headers=my_headers, json=part_one, timeout=10).json()

    if test_post_request_info["identifiers"][75:]:
        part_two = {"identifiers" : test_post_request_info["identifiers"][75:]}
        result_request["data"].extend(requests.post("https://api.scryfall.com/cards/collection", headers=my_headers, json=part_two, timeout=10).json()["data"])
        
    for card in result_request["not_found"]:
        missing_card = requests.get("https://api.scryfall.com/cards/named", headers=my_headers, params={"fuzzy" : card["name"]}).json()
        target_decklist.update({missing_card["name"] : target_decklist.get(card["name"])})
        target_decklist.pop(card["name"], None)
        time.sleep(0.1)
        
    return target_decklist

def aggregation_and_layout(target_decklist, collection, proxy_limit: int):
    checked_target_decklist = check_for_bullshit_not_found_cards(target_decklist)

    remaining_cards, matched_cards = compare_decklist(collection, checked_target_decklist)
    test_result = calculate_price(target_decklist)
    all_cards_with_prices = combine_total_result(remaining_cards, test_result)
    final_result, proxy_cards = calculate_total_price(all_cards_with_prices, proxy_limit)
    summ = 0
    missing_cards = {}
    cards_already_owned = {}
    cards_to_proxy = {}



    for card in final_result:       
        summ += (card[1][0] * card[1][1])

    


    
    for card in final_result:
        if card[1][0] != 0:
            
            missing_cards.update({card[0] : [card[1][0], card[1][1]]})


    
    for card in matched_cards:
        
        cards_already_owned.update({card: matched_cards.get(card)})

    
    for card in proxy_cards:
        
        cards_to_proxy.update({card: proxy_cards.get(card, 0)})

    return float(str(summ)[:5]), missing_cards, cards_already_owned, cards_to_proxy




    








