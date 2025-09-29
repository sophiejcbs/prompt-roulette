
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, AIMessage
import os
from dotenv import load_dotenv
import json

load_dotenv()

# Load the knowledge base
with open('bla.json', 'r') as f:
    knowledge_base = json.load(f)

st.set_page_config(page_title="Prompting Techniques Chatbot", page_icon=":robot_face:")

st.title("Prompting Techniques Chatbot")
st.write("Ask me about your use case, and I'll suggest the best prompting technique!")

# Initialize the Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)

# Function to get LLM response
def get_llm_response(user_message):
    # Prepare the context from the knowledge base
    context = " ".join([item['principle'] for item in knowledge_base])
    
    # Create the prompt with context
    prompt = f"""Based on the following knowledge base about prompting techniques, suggest the best technique for the user's use case.

    Knowledge Base:
    {context}

    User's use case: "{user_message}"

    Suggested prompting technique:"""

    response = llm([HumanMessage(content=prompt)])
    return response.content

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
if user_input := st.chat_input("What is your use case?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get LLM response
    with st.spinner("Thinking..."):
        response = get_llm_response(user_input)
        # Add LLM response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)
