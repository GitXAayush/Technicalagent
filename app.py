import streamlit as st
from agent import create_agent_instance

st.set_page_config(page_title="Local AI Agent", page_icon="🤖")
st.title("🤖 Local Ubuntu AI Agent")
st.write("Modular architecture using `llama3.2:1b` and custom tools.")

# Maintain a single running instance in session state
if "agent" not in st.session_state:
    st.session_state.agent = create_agent_instance()

user_input = st.text_input("Ask your agent a question:")

if user_input:
    with st.spinner("Agent is reasoning..."):
        try:
            # LangGraph agents take a dictionary with a "messages" key
            response = st.session_state.agent.invoke(
                {"messages": [("user", user_input)]}
            )

            # Extract the last message from the message history list
            final_reply = response["messages"][-1].content
            st.success(final_reply)

        except Exception as e:
            st.error(f"An error occurred: {e}")