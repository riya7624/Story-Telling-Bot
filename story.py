import streamlit as st
import pandas as pd 
import time
from google import genai

def cook_food(prompt):
    author="chetan bhagat"
    if prompt:

        msg = st.toast("collecting inspiration...")
        time.sleep(2)
        msg = st.toast("Writing...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="📜")
        time.sleep(2)
        st.write(f"So you want to write {prompt} today.")
        time.sleep(1)
        st.write("Let's see how you can write it.")
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Write a story  {prompt} inspired by {author}")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = "AIzaSyDlG63R8h8e4f_dqO-ePvL0z0SIOGMrGXg"   # YOUR API
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    # title 
    st.title("story generator")
    prompt = st.chat_input("What's in your mind?")
    cook_food(prompt)