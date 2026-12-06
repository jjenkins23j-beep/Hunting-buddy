import streamlit as st
from openai import OpenAI
import os

# Hunting Buddy AI
# Safety-first hunting information only.
# No detailed weapon use or hunting methods involving firearms or bows.

st.set_page_config(page_title="Hunting Buddy AI", page_icon="🏹")

st.title("Hunting Buddy AI")
st.write("Your guide to safe, legal, and ethical hunting. Ask about seasons, safety, regulations, or tips.")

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
"""

with st.sidebar:
    st.header("About")
    st.write("Starter app for Hunting Buddy AI.")
    st.markdown("""
    **Focus areas:**
    - Safety and laws
    - Seasons and regulations
    - Ethics and conservation
    - General tips
    """)
    st.info("Always follow local laws. Many states allow youth hunting with adult supervision.")

@st.cache_resource
def get_client():
    api_key = st.secrets.get("XAI_API_KEY") or os.getenv("XAI_API_KEY")
    if not api_key:
        return None
    return OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1"
    )

client = get_client()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm your Hunting Buddy. What would you like to know about safe and legal hunting?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about hunting..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if client is None:
        response = "**Setup needed:** Add your XAI_API_KEY in Streamlit Secrets, then refresh the page."
    else:
        try:
            completion = client.chat.completions.create(
                model="grok-4.7",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
                ],
                max_tokens=600,
                temperature=0.7
            )
            response = completion.choices[0].message.content
        except Exception as e:
            response = f"**Error:** {str(e)}\n\nCheck that your API key is correct in Secrets and that you have credits."

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Educational only. Always follow official hunting regulations and complete hunter education.")
