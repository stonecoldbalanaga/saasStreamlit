import streamlit as st

st.title("Generative AI started")

st.sidebar.header("Categories")

slider_val = st.slider("Choose your hourly rate", min_value=100, max_value=1000, value=250)
st.write(f"your hourly rate is {slider_val}$")

if st.sidebar.checkbox("info"):
    st.write("More information after choices")

option = st.selectbox("choose a type", ["select one","Full Time", "Part Time", "Contract", "Hourly"])
st.write(f"The selected Employment Type is {option}")

dateInput = st.sidebar.date_input("pick a date")
st.write(f"selected date is : {dateInput}")

page = st.radio("Choose a page", ["Home", "Products", "About us", "Help"],horizontal=True)
st.title(f"Welcome to the {page} Page!!")

if 'counter' not in st.session_state:
    st.session_state.counter = 0

hit_rate = st.button("submit")
if hit_rate:
    st.session_state.counter+=1
st.write(f"No of hits on submission is {st.session_state.counter}")