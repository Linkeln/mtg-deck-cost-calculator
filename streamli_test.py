import streamlit as st
import deck_cost_calculator as cal

st.title("Говно из жопы")

st.text("Что-то где-то")

st.metric("Поесть говна", "500")


st.success("Ты поел говна!")

st.info("Говно вонь")

st.error("Предупреждаю о говне")
text_test = st.text_area("Колоду на бочку бля")

if text_test:   
    print(text_test)
    # with open("MyCollection.txt", "r", encoding="utf-8") as f:
    #     the_collection = cal.read_decklist(f)

    # st.text(cal.aggregation_and_layout(cal.read_decklist(text_test), the_collection, 8))
    