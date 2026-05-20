import openai
import streamlit as st

st.title('Summary Tool with Paid Translator')
tab1, tab2 = st.tabs(['Free', 'Subscription'])

with tab1:
    st.write("This is the Free Tool")
    ta1 = st.text_area("Enter your Text summary here..")
    if st.button('summarize') and ta1 and ta1 != '':
        response = openai.ChatCompletion.create(
            model= "",

        )