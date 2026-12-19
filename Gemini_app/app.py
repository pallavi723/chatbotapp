
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Streamlit page
st.title("Gemini LLM Application")
st.write("Ask any question to Gemini AI")

# User input
prompt = st.text_area("Enter your question")

if st.button("Generate Response"):

    if not api_key:
        st.error("Google API key not found!")

    elif prompt:

        client = genai.Client(api_key=api_key)

        with st.spinner("Generating response..."):

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

        st.subheader("Gemini Response")
        st.write(response.text)

    else:
        st.warning("Please enter a question")
