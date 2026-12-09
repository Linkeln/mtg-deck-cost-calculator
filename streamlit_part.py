import streamlit as st
import deck_cost_calculator as cal

st.title("и1")

with open("MyCollection.txt", "r", encoding="utf-8") as f:
         collection = f.read()
pasted_decklist = st.text_area("huiasd")

if pasted_decklist:
    sum_price, missing_cards, cards_already_owned, cards_to_proxy = cal.aggregation_and_layout(cal.read_decklist(pasted_decklist), collection=cal.read_decklist(collection), proxy_limit=8)
    st.header(("Итого нужно " + str(sum_price) + " EUR"))

    st.header("Карты, которых тебе недостаёт")
    for card in missing_cards:
        st.write(card, missing_cards.get(card, 0)[0], "(", missing_cards.get(card, 0)[1],"EUR за шт.)")

    st.header("Карты, которые у тебя уже есть в квартире")
    for card in cards_already_owned:
        st.write(card, "(", cards_already_owned.get(card, 0)," шт.)")

    st.header("Карты, которые придется напечатать")
    for card in cards_to_proxy:
        st.write(card, "(", cards_to_proxy.get(card, 0)," шт.)")