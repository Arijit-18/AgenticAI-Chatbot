import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import loadStreamlitUI

def load_langgraph_agentic_ai_ui():
    """
    Load the Streamlit UI for Langgraph Agentic AI.
    This function initializes the UI loader, retrieves user controls, and returns them for further processing.
    """
    ui_loader = loadStreamlitUI()
    user_input = ui_loader.load_ui()
    if not user_input.get('selected_llm'):
        st.error("Failed to load user input from UI.")
        return 
    
    user_messages = st.chat_input("Type your message here...")
    # if(user_messages):