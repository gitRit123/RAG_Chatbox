import streamlit as st
import requests

st.set_page_config(page_title="RAG Chatbot", layout="centered")
st.title("🤖 RAG-Based Chatbot")

query = st.text_input("Enter your question")

if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a question")
    else:
        try:
            res = requests.post(
                "http://127.0.0.1:8000/chat",
                params={"query": query},
                timeout=60
            )

            # 👇 Check before parsing JSON
            if res.status_code != 200:
                st.error(f"Backend error: {res.text}")
            else:
                data = res.json()
                st.success("Answer:")
                st.write(data.get("answer", "No answer returned"))

        except Exception as e:
            st.error(f"Request failed: {e}")
