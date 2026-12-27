
import streamlit as st
from ai_engine import ask_ai

st.set_page_config(
    page_title="AI Business Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Business Assistant")
st.caption("Your AI-powered business growth partner")

st.divider()

st.subheader("Ask your business question")

question = st.text_area(
    "What would you like help with?",
    placeholder="Example: Create a marketing strategy for my new business..."
)

if st.button("Generate Answer", type="primary"):

    if question.strip():

        with st.spinner("Generating your answer..."):

            try:
                answer = ask_ai(question)

                st.subheader("AI Response")
                st.write(answer)

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a question first.")
