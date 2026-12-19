import streamlit as st
import deck_cost_calculator as cal



st.title("Калькулятор стоимости колоды с учетом коллекции и прокси лимита")

with open("MyCollection.txt", "r", encoding="utf-8") as f:
         collection = f.read()
pasted_decklist = st.text_area("Введи деклист (mtggoldfish: copy for arena; moxfield: copy as plain text)")
proxy_limit = st.selectbox("лимит проксей", options=[0, 8, 10, 16, 30])

go_button = st.button("Начать подсчет ебать")
if pasted_decklist and go_button:
    sum_price, missing_cards, cards_already_owned, cards_to_proxy = cal.aggregation_and_layout(cal.read_decklist(pasted_decklist), collection=cal.read_decklist(collection), proxy_limit=proxy_limit)
    st.header(("Итого нужно " + str(sum_price) + " EUR"))

    st.header("Карты, которых тебе недостаёт")
    for card in missing_cards:
        st.write(card, missing_cards.get(card, 0)[0], "(", missing_cards.get(card, 0)[1],"EUR за шт.)")

    st.header("Карты, которые у тебя уже есть в квартире")
    if cards_already_owned:
        for card in cards_already_owned:
            st.write(card, "(", cards_already_owned.get(card, 0)," шт.)")
    else:
         st.write("А нихуя у тебя и нет братан")

    st.header("Карты, которые придется напечатать")
    for card in cards_to_proxy:
        st.write(card, "(", cards_to_proxy.get(card, 0)," шт.)")