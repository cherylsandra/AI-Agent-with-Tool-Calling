import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="My AI Agent",
    page_icon="🤖"
)

st.title("🤖 My AI Agent")
st.write("Welcome! Let's build an intelligent AI Agent.")

# Initialize memory
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Initialize tool-call counter
if "tool_calls" not in st.session_state:
    st.session_state.tool_calls = 0

# Gemini connection
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# Calculator tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""
    st.session_state.tool_calls += 1

    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception:
        return "Invalid calculation"


st.divider()
st.divider()
st.subheader("🔐 Human Approval Demo")

st.write("The AI Agent requires user approval before performing an action.")

if st.button("Request Approval"):
    st.session_state.approval_requested = True

if st.session_state.get("approval_requested", False):

    st.warning("The Agent is requesting your permission.")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Approve"):
            st.success("Action approved!")

    with col2:
        if st.button("Reject"):
            st.error("Action rejected!")
            st.session_state.approval_requested = False
st.subheader("💬 Chat with your AI Agent")
st.info("🟢 AI Agent is online and ready!")
st.metric(
    label="Calculator Tool Calls",
    value=st.session_state.tool_calls
)

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.text_input("Enter your task:")

if st.button("Run Agent"):

    if user_input:

        with st.spinner("Agent is thinking..."):

            # Prepare conversation memory
            conversation_context = "\n".join(
                [
                    f"{message['role']}: {message['content']}"
                    for message in st.session_state.messages
                ]
            )

            conversation_context += f"\nuser: {user_input}"

            # Generate response with error handling
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation_context,
                    config={
                        "tools": [calculator]
                    }
                )

                agent_reply = response.text or "No response received."

            except Exception as e:
                agent_reply = f"Something went wrong: {e}"

            # Save conversation
            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": agent_reply
            })

            st.rerun()
