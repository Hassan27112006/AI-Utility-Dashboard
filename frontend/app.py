import streamlit as st
import requests

BASE = "http://127.0.0.1:5000"

st.title("AI Utility Dashboard")

menu = st.sidebar.selectbox("Menu", ["Weather","News","Jokes","Recipes","Vehicle","Stocks","NASA"])

if menu == "Weather":
    city = st.text_input("City")
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/weather?city={city}").json())

elif menu == "News":
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/news").json())

elif menu == "Jokes":
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/joke").json())

elif menu == "Recipes":
    dish = st.text_input("Dish")
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/recipe?dish={dish}").json())

elif menu == "Vehicle":
    model = st.text_input("Model")
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/vehicle?model={model}").json())

elif menu == "Stocks":
    sym = st.text_input("Symbol")
    if st.button("Get"):
        st.write(requests.get(f"{BASE}/stock?symbol={sym}").json())

elif menu == "NASA":
    if st.button("Get"):
        data = requests.get(f"{BASE}/nasa").json()
        st.image(data["url"])
        st.write(data["title"])
