
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

import os
import streamlit as st
from groq import Groq

st.set_page_config(page_title=APP_TITLE, page_icon="🤖")

st.title(APP_TITLE)
st.write("Welcome! Choose what you want AI to do.")

task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate", "Write"]
)

user_text = st.text_area(
    "Enter your text here",
    height=180,
    placeholder="Type or paste your text here..."
)

if st.button("Go"):
    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "AI setup is incomplete. Please add your Groq API key."
            )

        else:
            try:
                client = Groq(api_key=api_key)

                prompts = {
                    "Summarize": "Summarize this text in simple English:",
                    "Translate": "Translate this text into Hindi:",
                    "Write": "Write a clear, short and professional email or message based on this text:"
                }

                with st.spinner("AI is working..."):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "user",
                                "content": prompts[task] + "\n\n" + user_text
                            }
                        ]
                    )

                st.subheader("AI Answer")
                st.write(response.choices[0].message.content)

            except Exception:
                st.error(
                    "Sorry, something went wrong. Please try again later."
                )
