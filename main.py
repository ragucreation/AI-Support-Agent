import streamlit as st
from PIL import Image
import os
import json
from agent.brain import support_brain
from agent.ticket_system import Ticket, format_escalation_summary
from agent.kb_engine import kb_engine

# Page Configuration
st.set_page_config(
    page_title="AI Support Agent | 24/7 Virtual Support",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if os.path.exists("assets/style.css"):
    local_css("assets/style.css")

# Initialize Session State
if "history" not in st.session_state:
    st.session_state.history = []
if "tickets" not in st.session_state:
    st.session_state.tickets = []

# --- Sidebar ---
with st.sidebar:
    st.title("🤖 Agent Control")
    st.markdown("---")
    
    st.subheader("📁 Knowledge Base")
    if st.button("Reload Documentation 🔄"):
        kb_engine.load_documents()
        st.success("KB Updated!")
        
    st.markdown("---")
    st.subheader("📜 Ticket Registry")
    for t in st.session_state.tickets[-5:]:
        with st.expander(f"{t['id']} - {t['type']}"):
            st.write(f"**Urgency:** {t['urgency']}")
            st.write(f"**Action:** {t['action']}")
            st.caption(t['time'])

# --- Main Layout ---
st.title("🛡️ AI Support Dashboard")
st.markdown("Automated Intelligent Customer Support System")

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.subheader("💬 New Inquiry")
    with st.container():
        query_text = st.text_area("Describe your issue:", placeholder="Help me with my subscription error...", height=150)
        
        uploaded_file = st.file_uploader("Attach Logs or Screenshots (Optional)", type=["jpg", "png", "txt", "log"])
        
        image = None
        if uploaded_file:
            if uploaded_file.type.startswith("image"):
                image = Image.open(uploaded_file)
                st.image(image, caption="Attached Visual Context", use_container_width=True)
            else:
                st.info("Log file attached. Brain will process log context.")
        
        btn_col1, btn_col2 = st.columns(2)
        process_btn = btn_col1.button("Process Inquiry ⚡", use_container_width=True)
        clear_btn = btn_col2.button("Clear History 🗑️", use_container_width=True)
        
        if clear_btn:
            st.session_state.history = []
            st.rerun()

with col_right:
    st.subheader("🔬 Issue Analysis")
    
    if process_btn and query_text:
        with st.spinner("Analyzing intent and retrieving solutions..."):
            # 1. Process with Brain
            analysis = support_brain.process_query(query_text, image)
            
            # 2. Create Ticket
            ticket_obj = Ticket(query_text, analysis)
            st.session_state.tickets.append(ticket_obj.to_dict())
            
            # 3. Handle Escalation logic
            full_solution = analysis.get("solution", "No solution found.")
            if analysis.get("recommended_action") == "Escalate":
                esc_summary = support_brain.generate_escalation_summary(ticket_obj)
                full_solution = f"⚠️ **ESCALATION REQD** ⚠️\n\n{full_solution}\n\n---\n{format_escalation_summary(ticket_obj, esc_summary)}"
            
            # 4. Update History
            st.session_state.history.append({"user": query_text, "ai": analysis})

    if st.session_state.history:
        latest = st.session_state.history[-1]
        res = latest["ai"]
        
        # Dashboard Cards
        m1, m2, m3 = st.columns(3)
        m1.metric("Issue Type", res.get("issue_type", "N/A"))
        
        urgency = res.get("urgency", "Normal")
        m2.metric("Urgency", urgency)
        
        m3.metric("Sentiment", res.get("sentiment", "Neutral"))
        
        st.markdown("### ✍️ Suggested Response")
        st.markdown(res.get("solution", "Processing..."))
        
        if res.get("recommended_action") == "Escalate":
            st.warning("🚨 This issue has been flagged for human escalation.")
            if st.button("Generate Escalation Report 📋"):
                st.code(format_escalation_summary(Ticket(latest["user"], res), "Summarizing for agent..."), language="markdown")
        else:
            st.success("✅ Issues likely resolvable via automation.")
            
        with st.expander("🔍 Full Analysis Data"):
            st.json(res)
    else:
        st.info("Provide an inquiry and click 'Process' to see results.")

# --- Bottom Transcript ---
st.markdown("---")
st.subheader("🕒 Recent Conversations")
for item in reversed(st.session_state.history[-3:]):
    with st.container():
        st.markdown(f'<div class="chat-bubble user-bubble">**User:** {item["user"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="chat-bubble ai-bubble">**AI Agent:** {item["ai"].get("status_summary")}</div>', unsafe_allow_html=True)
