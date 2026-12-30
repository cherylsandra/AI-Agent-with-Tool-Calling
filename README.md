# 🤖 AI Agent with Tool Calling & Conversation Memory

## Project Overview
An interactive AI Agent built using Python, Streamlit and Google's Gemini API. The application demonstrates AI-powered conversations, calculator tool integration and short-term conversation memory.

## Features
- Gemini-powered AI responses
- Calculator function calling
- Session-based conversation memory
- Live calculator tool-call counter
- Error handling
- Interactive Streamlit interface
- Human-in-the-Loop approval demonstration
- User-controlled action approval and rejection
- Calculator tool execution tracking

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK

## How It Works
1. User enters a task.
2. Gemini processes the request.
3. The calculator tool can be selected for mathematical tasks.
4. The agent generates a response.
5. Conversation history is maintained during the session.

## Installation

Install the required libraries:

```bash
pip install streamlit google-genai
```

## Run the Application

```bash
streamlit run app.py
```

## Security
The Gemini API key is stored using Streamlit secrets and should never be committed to GitHub.

## Learning Outcomes
- Understanding AI Agent architecture
- Learning function and tool calling
- Implementing conversation memory
- Integrating LLM APIs with Python
- Building interactive AI applications
