
import streamlit as st
import pandas as pd

from ticket_functions import get_all_tickets
from ai_assistant import chat_with_assistant

st.set_page_config(
    page_title="AI Support Ticket Assistant",
    page_icon="🎫",
    layout="wide"
)

st.title("🎫 AI Support Ticket Management Assistant")
st.caption("Your AI-powered support ticket assistant")

# Chat session storage
if "messages" not in st.session_state:
    st.session_state.messages = []

if "previous_response_id" not in st.session_state:
    st.session_state.previous_response_id = None

# Chat interface
st.subheader("🤖 Chat with AI Assistant")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("How can I help you today?")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    try:
        reply, response_id = chat_with_assistant(
            user_input,
            st.session_state.previous_response_id
        )

        st.session_state.previous_response_id = response_id

    except Exception as e:
        reply = f"Sorry, something went wrong: {e}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()

st.divider()

# Dashboard
st.subheader("📊 Ticket Dashboard")

tickets = get_all_tickets()

total = len(tickets)
open_count = sum(1 for t in tickets if t.get("status") == "Open")
progress_count = sum(1 for t in tickets if t.get("status") == "In Progress")
resolved_count = sum(1 for t in tickets if t.get("status") == "Resolved")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tickets", total)
col2.metric("Open", open_count)
col3.metric("In Progress", progress_count)
col4.metric("Resolved", resolved_count)

st.divider()

st.subheader("📋 All Support Tickets")

if tickets:
    df = pd.DataFrame(tickets)

    columns = [
        "ticket_id",
        "name",
        "issue",
        "priority",
        "status"
    ]

    st.dataframe(
        df[columns],
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No tickets available yet.")

if st.button("🔄 Refresh Dashboard"):
    st.rerun()
