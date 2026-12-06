import streamlit as st

# Free Hunting Buddy AI - No API key needed
# Safety-first information only. No weapon methods.

st.set_page_config(page_title="Hunting Buddy AI", page_icon="🏹")

st.title("Hunting Buddy AI")
st.write("Your free guide to safe, legal, and ethical hunting. Ask about seasons, safety, regulations, or tips.")

# Simple knowledge base
TIPS = {
    "safety": "Always wear hunter orange. Tell someone where you are going. Complete a hunter education course. Hunt with an adult if you are under 18.",
    "laws": "Hunting laws are different in every state. Check your state's official wildlife agency website for current seasons, licenses, and age rules. Many states allow youth hunting with a licensed adult.",
    "seasons": "Seasons change every year. Look up your state DNR or Fish and Wildlife site for the latest dates for deer, turkey, and other game.",
    "ethics": "Follow fair chase rules. Only take what you will use. Respect private land and get permission. Practice conservation.",
    "license": "Most states require a hunting license starting at age 12–16. Youth often need an adult supervisor. Check your state rules.",
    "general": "Focus on safety, legal seasons, and hunter education. Always verify information on official government wildlife sites."
}

def get_answer(question):
    q = question.lower()
    if any(word in q for word in ["safe", "safety", "orange", "accident"]):
        return TIPS["safety"]
    if any(word in q for word in ["law", "legal", "rule", "license", "age", "permit"]):
        return TIPS["laws"] + " " + TIPS["license"]
    if any(word in q for word in ["season", "when", "date", "open"]):
        return TIPS["seasons"]
    if any(word in q for word in ["ethic", "fair", "conservation", "respect"]):
        return TIPS["ethics"]
    return TIPS["general"] + " Ask me about safety, laws, seasons, or ethics."

with st.sidebar:
    st.header("About")
    st.write("Free version — no API key required.")
    st.markdown("""
    **Topics:**
    - Safety
    - Laws and licenses
    - Seasons
    - Ethics and conservation
    """)
    st.info("Always check official state wildlife websites for the latest rules.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm your free Hunting Buddy. Ask me about safety, laws, seasons, or ethics."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about hunting..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_answer(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Free educational tool. Not a substitute for official regulations or hunter education.")
