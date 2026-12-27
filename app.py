import streamlit as st

from rag.generator import generate_answer

st.title("Yo-kai Watch AI Scout Assistant")

st.write("An AI chatbot that answers questions about different kinds of Yo-kai!")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_area("Enter a question:")

if st.button("Get answer"):
    if user_input.strip():
        with st.spinner("Finding an answer..."):
            answer = generate_answer(user_input)

            st.session_state.messages.append({
              "role": "user",
              "content": user_input
            })

            st.session_state.messages.append({
              "role": "assistant",
              "content": answer
            })
        st.write(answer)
    else:
        st.warning("Enter a question first.")

st.write("Conversation History")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])