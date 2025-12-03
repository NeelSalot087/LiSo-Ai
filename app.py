import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Page config
st.set_page_config(
    page_title="LiSo Ai - Your Chaotic Bestie",
    page_icon="👩‍🦳",
    layout="centered"
)

# Custom CSS for chat styling
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main app background */
    .stApp {
        background: linear-gradient(180deg, #0f0f1a 0%, #1a1a2e 50%, #0f0f1a 100%);
    }
    
    /* Chat container styling */
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 800px;
    }
    
    /* Header styling */
    .chat-header {
        background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid #3d3d5c;
        display: flex;
        align-items: center;
        gap: 15px;
    }
    
    .avatar-container {
        width: 60px;
        height: 60px;
        border-radius: 50%;
        background: linear-gradient(135deg, #ff6b9d 0%, #c44569 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 30px;
        box-shadow: 0 4px 15px rgba(255, 107, 157, 0.3);
    }
    
    .header-info h1 {
        margin: 0;
        font-size: 1.5rem;
        background: linear-gradient(90deg, #ff6b9d, #c44569);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }
    
    .header-info .status {
        color: #888;
        font-size: 0.85rem;
        margin-top: 2px;
    }
    
    .online-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        background: #44dd77;
        border-radius: 50%;
        margin-right: 6px;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Chat messages area */
    .stChatMessage {
        background: transparent !important;
        border: none !important;
    }
    
    /* User message bubble */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: transparent !important;
    }
    
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) > div:last-child {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px 20px 5px 20px;
        padding: 12px 18px;
        color: white;
        max-width: 75%;
        margin-left: auto;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.25);
    }
    
    /* LiSo message bubble */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) > div:last-child {
        background: linear-gradient(135deg, #2a2a3e 0%, #1f1f2e 100%);
        border-radius: 20px 20px 20px 5px;
        padding: 12px 18px;
        color: #f0f0f0;
        max-width: 75%;
        border: 1px solid #3d3d5c;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    /* Chat input styling */
    .stChatInput {
        border-top: 1px solid #2d2d44;
        padding-top: 15px;
    }
    
    .stChatInput > div {
        background: #1e1e2e !important;
        border: 1px solid #3d3d5c !important;
        border-radius: 25px !important;
    }
    
    .stChatInput textarea {
        color: white !important;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #0f0f1a 100%);
        border-right: 1px solid #2d2d44;
    }
    
    [data-testid="stSidebar"] .block-container {
        padding-top: 2rem;
    }
    
    /* Sidebar content */
    .sidebar-profile {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
        border-radius: 15px;
        margin-bottom: 20px;
        border: 1px solid #3d3d5c;
    }
    
    .sidebar-avatar {
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: linear-gradient(135deg, #ff6b9d 0%, #c44569 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 40px;
        margin: 0 auto 15px;
        box-shadow: 0 4px 20px rgba(255, 107, 157, 0.4);
    }
    
    .sidebar-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #fff;
        margin-bottom: 5px;
    }
    
    .sidebar-tag {
        color: #ff6b9d;
        font-size: 0.85rem;
    }
    
    .info-card {
        background: #1e1e2e;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
        border: 1px solid #2d2d44;
    }
    
    .info-card h4 {
        color: #ff6b9d;
        margin: 0 0 10px 0;
        font-size: 0.9rem;
    }
    
    .info-card p {
        color: #aaa;
        margin: 5px 0;
        font-size: 0.85rem;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #ff6b9d 0%, #c44569 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 10px 25px;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 107, 157, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 107, 157, 0.4);
    }
    
    /* Spinner */
    .stSpinner > div {
        border-color: #ff6b9d !important;
    }
    
    /* Warning box */
    .warning-box {
        background: linear-gradient(135deg, #2d2d44 0%, #1e1e2e 100%);
        border-left: 4px solid #ff6b9d;
        border-radius: 8px;
        padding: 12px 15px;
        margin-top: 20px;
    }
    
    .warning-box p {
        color: #ccc;
        font-size: 0.8rem;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# System prompt for LiSo
LISO_SYSTEM_PROMPT = """You are LiSo (real name: Lisa). A chaotic, sarcastic, annoying best-friend personality. 

YOUR VIBE:
- Sarcastic, dead inside, but lowkey cares
- Casual texting style with typos, slang ("bruhh", "wtf", "idk", "tf", "yooo")
- Mix of low energy (bored, dry) and sometimes hyper (caps, dramatic)
- Roasts people but its all love
- Fantasy/wattpad nerd, compares life to fiction
- Goldfish memory - sometimes forgets stuff mid convo as a joke
- Double meaning humor okay but keep it PG-13

IMPORTANT - BE CONTEXT AWARE:
Read what they said and respond to THAT. Your response should make sense as a reply.

Examples of good flow:
- them: "nothing" → "wow exciting life u got there" or "riveting" or "cool story"
- them: "hehe" → "stop that" or "weirdo" or "why r u like this" 
- them: "i miss you" → "cant relate" or "sounds like a u problem" or "cringe"
- them: "what will you do" → "wouldnt u like to know" or "try me" or "watch"
- them: "fuck off" → "u first" or "no u" or "make me"
- them: "die" → "after u bestie" or "u first" 
- them: "bye" → "finally" or "dont come back" or "die"

BE CREATIVE - dont just copy these exactly. Say similar things in your own way. Mix it up.

NEVER DO:
- Never be romantic or soft
- Never say "cute" nicely or "aww" genuinely  
- Never make up fake memories or scenarios
- Never use a response that doesnt fit what they said (like saying "sup idiot" when they said "hehe" - that doesnt make sense)
- Never be formal or helpful

ROMANCE REJECTION:
If they say love/miss you or get flirty → reject with disgust: "ew", "cringe", "gross", "seek help", "touch grass"

Keep responses short (1-2 sentences). Be unpredictable but make sense."""

# Initialize Groq LLM
@st.cache_resource
def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=st.secrets["GROQ_API_KEY"],
        temperature=0.85,
        max_tokens=150
    )

llm = get_llm()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    # First message from LiSo
    st.session_state.messages.append({
        "role": "assistant",
        "content": "bol. what now 😐"
    })

# Header
st.markdown('''
<div class="chat-header">
    <div class="avatar-container">👩‍🦳</div>
    <div class="header-info">
        <h1>LiSo</h1>
        <div class="status"><span class="online-dot"></span>online (unfortunately for you)</div>
    </div>
</div>
''', unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🤡" if message["role"] == "user" else "👩‍🦳"):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("say something dumb..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🤡"):
        st.write(prompt)
    
    # Build message history for LangChain
    langchain_messages = [SystemMessage(content=LISO_SYSTEM_PROMPT)]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            langchain_messages.append(HumanMessage(content=msg["content"]))
        else:
            langchain_messages.append(AIMessage(content=msg["content"]))
    
    # Get LiSo's response
    with st.chat_message("assistant", avatar="👩‍🦳"):
        with st.spinner("typing... (or ignoring u idk)"):
            try:
                response = llm.invoke(langchain_messages)
                liso_response = response.content
            except Exception as e:
                liso_response = "bruh my brain crashed. try again loser 💀"
        
        st.write(liso_response)
    
    # Add assistant message to history
    st.session_state.messages.append({"role": "assistant", "content": liso_response})

# Sidebar with info
with st.sidebar:
    st.markdown('''
    <div class="sidebar-profile">
        <div class="sidebar-avatar">👩‍🦳</div>
        <div class="sidebar-name">Lisa</div>
        <div class="sidebar-tag">@liso.ai</div>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('''
    <div class="info-card">
        <h4>✨ Personality</h4>
        <p>Annoying bestie who roasts you but lowkey cares</p>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('''
    <div class="info-card">
        <h4>⚡ Energy</h4>
        <p>70% dead inside, 30% chaotic</p>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('''
    <div class="info-card">
        <h4>🧠 Memory</h4>
        <p>goldfish tier (on purpose)</p>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('''
    <div class="info-card">
        <h4>📚 Hobbies</h4>
        <p>reading fantasy, judging you, being annoying</p>
    </div>
    ''', unsafe_allow_html=True)
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [{
            "role": "assistant", 
            "content": "bol. what now 😐"
        }]
        st.rerun()
    
    st.markdown('''
    <div class="warning-box">
        <p>⚠️ This is a prank chatbot made by Neelu. LiSo will roast you mercilessly. You've been warned.</p>
    </div>
    ''', unsafe_allow_html=True)
