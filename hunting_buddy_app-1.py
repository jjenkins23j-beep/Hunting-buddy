import streamlit as st
import os

# Simple Hunting Buddy AI - Starter App
# Focuses on safety, regulations, ethics, seasons, and general tips.
# IMPORTANT: Does not provide detailed methods for using weapons.
# Always check local laws and hunt with adult supervision if under 18.

st.set_page_config(page_title="Hunting Buddy AI", page_icon="🏹")

st.title("Hunting Buddy AI")
st.write("Your guide to safe, legal, and ethical hunting. Ask about seasons, safety, regulations, or tips.")

# System prompt for the AI (use with your LLM API)
SYSTEM_PROMPT = """
You are Hunting Buddy, a helpful AI for hunters of all ages. Provide accurate, safety-first information on hunting.

Rules:
- Always prioritize safety and legal compliance.
- Recommend checking official state wildlife agency websites for current seasons, licenses, and rules.
- Emphasize hunter education, ethics, and conservation.
- For users under 18, stress the need for adult supervision and proper licenses.
- Cover: hunting seasons by region, species identification, land access, gear basics (without weapon handling), tracking, calling, preparation, conservation.
- Do NOT describe methods of using firearms, bows, or other weapons to take animals.
- Do NOT give step-by-step killing or field dressing instructions that involve weapons.
- Redirect any weapon use questions to professional training or official resources.
- Keep responses family-friendly, clear, and educational.
- Cite sources when possible, like state DNR sites.
"""

# Sidebar for info
with st.sidebar:
    st.header("About")
    st.write("This is a starter app for your Hunting Buddy AI.")
    st.write("**Focus areas:**")
    st.markdown("""
    - Safety and laws
    - Seasons and regulations
    - Ethics and conservation
    - General tips
    """)
    st.info("Always follow local laws. Ages vary by state — many allow youth hunting with adult supervision.")

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm your Hunting Buddy. What would you like to know about safe and legal hunting? Try asking about seasons, safety tips, or regulations in your state."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask about hunting..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Placeholder response - replace with real LLM call using your API key
    # Example: use openai or xAI API with SYSTEM_PROMPT
    response = f"**Safety reminder:** Always check your state's official wildlife site for current rules. Hunting ages and supervision rules vary — many states allow young hunters with a licensed adult.\n\nFor your question about '{prompt}': This starter uses a placeholder. Connect an LLM API (like Grok or OpenAI) to give full answers based on the system prompt in the code.\n\n**General tip:** Complete a hunter education course. Focus on conservation and ethical practices."

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Starter code for educational purposes. Not a substitute for official training or regulations. User is responsible for compliance with all laws.")
