import streamlit as st

st.title("🩺 Health Chatbot")

st.write("Ask your health questions")

user_input = st.text_input("Enter your question:")

if st.button("Ask"):
    if user_input:
        if "headache" in user_input.lower():
            st.write("💬 Drink water, take rest, avoid screens. If severe, consult a doctor.")
        elif "fever" in user_input.lower():
            st.write("💬 Stay hydrated and rest. If it continues, consult a doctor.")
        else:
            st.write("💬 I'm a basic health bot. For serious issues, consult a doctor.")
