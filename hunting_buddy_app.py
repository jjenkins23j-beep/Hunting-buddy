import streamlit as st

# Free Hunting Buddy AI - Improved version
# Safety-first, family-friendly, no weapon methods.
# Completely free — no API key required.

st.set_page_config(page_title="Hunting Buddy AI", page_icon="🏹", layout="wide")

st.title("🏹 Hunting Buddy AI")
st.markdown("Your free guide to **safe, legal, and ethical** hunting. Ask about seasons, rules, tips, youth hunting, or conservation.")

# Expanded knowledge base with links
ANSWERS = {
    "safety": """**Safety first:**
- Wear hunter orange so others can see you.
- Tell someone your plans and when you will return.
- Complete a hunter education course.
- If you are under 18, hunt with a licensed adult.
- Know your target and what is beyond it.
- Check weather and pack water, snacks, and a first-aid kit.

Official resources: [Hunter-Ed.com](https://www.hunter-ed.com/)""",

    "laws_general": """**Hunting laws:**
Every state has its own rules for seasons, licenses, bag limits, and age requirements.
- Most states require a license starting around age 12–16.
- Youth often need adult supervision.
- Always check the official state wildlife website before you go.

Find your state: [State Wildlife Agencies](https://www.fws.gov/partner/state-wildlife-agencies)""",

    "arkansas": """**Arkansas deer season 2026-27** (approximate — always verify):
- Early buck archery: Aug 29–31, 2026
- Archery: Sept 26, 2026 – Feb 28, 2027
- Modern gun opens: Nov 14, 2026 (closing dates vary by zone)
- Christmas hunt: Dec 26–28 in many zones

**Official source:** [Arkansas Game and Fish Commission](https://www.agfc.com/)
Also check zone maps and bag limits on their site.""",

    "ethics": """**Ethics and fair chase:**
- Only take animals you will use.
- Respect private land — always get permission.
- Follow fair chase principles.
- Support conservation (habitat, license fees help wildlife).
- Leave no trace.

Learn more: [Boone and Crockett Club – Fair Chase](https://www.boone-crockett.org/fair-chase)""",

    "youth": """**Youth hunting tips:**
- Many states have special youth seasons and lower age requirements with adult supervision.
- Complete hunter education early.
- Start with safety and scouting before focusing on harvest.
- Adult must usually be licensed and nearby.

Check your state wildlife site for exact youth rules.""",

    "gear": """**Basic gear (no weapon details):**
- Hunter orange clothing
- Comfortable boots and layers for weather
- Binoculars or spotting scope
- Map or GPS / phone with offline maps
- Water, snacks, first-aid kit
- Tags and license on your person

Focus on being prepared and visible.""",

    "conservation": """**Conservation:**
Hunting license fees and taxes on gear fund wildlife management and habitat.
- Support your state wildlife agency.
- Practice selective harvest.
- Report poaching if you see it.

More info: [Wildlife Management Institute](https://wildlifemanagement.institute/)""",

    "general": """I can help with:
- Safety tips
- Laws and licenses
- Season info (especially Arkansas deer)
- Youth hunting
- Ethics and conservation
- Basic gear

Try asking something specific like “Arkansas deer season” or “youth hunting rules”. Always double-check official state websites."""
}

def get_answer(question: str) -> str:
    q = question.lower()
    
    if "arkansas" in q and any(w in q for w in ["deer", "season", "when", "open", "close", "date"]):
        return ANSWERS["arkansas"]
    if any(w in q for w in ["safe", "safety", "orange", "accident", "prepare"]):
        return ANSWERS["safety"]
    if any(w in q for w in ["youth", "kid", "child", "under 18", "age", "young"]):
        return ANSWERS["youth"]
    if any(w in q for w in ["ethic", "fair chase", "conservation", "respect", "habitat"]):
        return ANSWERS["ethics"] + "\n\n" + ANSWERS["conservation"]
    if any(w in q for w in ["gear", "equipment", "what to bring", "pack", "clothes"]):
        return ANSWERS["gear"]
    if any(w in q for w in ["law", "legal", "license", "permit", "rule", "regulation"]):
        return ANSWERS["laws_general"]
    if any(w in q for w in ["season", "when", "date", "open", "close"]):
        return "Seasons change every year and vary by state and zone. " + ANSWERS["arkansas"] if "arkansas" in q else ANSWERS["general"]
    
    return ANSWERS["general"]

with st.sidebar:
    st.header("About this free version")
    st.write("No API key needed. Answers are built-in for safety and education.")
    st.markdown("""
    **Try asking:**
    - Arkansas deer season
    - Safety tips
    - Youth hunting rules
    - Ethics and conservation
    - What gear to bring
    """)
    st.info("Always verify dates and rules on official state wildlife websites.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm your free Hunting Buddy. Ask me about safety, seasons, laws, youth hunting, ethics, or gear. I can give more detailed answers and links."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about hunting (try 'Arkansas deer season' or 'safety tips')..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_answer(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Free educational tool only. Not a substitute for official regulations, hunter education, or professional advice. Always follow the law and verify information.")
