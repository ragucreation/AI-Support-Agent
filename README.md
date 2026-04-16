# 🤖 AI Support Agent

### Intelligent Customer Support Automation System

The **AI Support Agent** is a 24/7 virtual support executive designed to handle multi-modal customer inquiries (Text, Images, Logs), analyze sentiment, and provide instant resolutions using a Knowledge Base (RAG).

---

## 🚀 Key Features

- **🧠 Intelligent Query Understanding**: Detects issue type (Technical, Billing, General), Urgency (Critical, Medium, Low), and Customer Sentiment.
- **📚 RAG-based Knowledge Retrieval**: Integrates with a FAISS vector database to provide context-aware solutions from your documentation.
- **📸 Multi-Modal Support**: Accepts screenshots and log files. The brain analyzes visual context (like error messages or UI bugs) to provide accurate fixes.
- **🛡️ Ticket Classification & Escalation**: Automatically categorizes inquiries and generates detailed escalation reports for human agents when needed.
- **✨ Premium UI**: A modern, Glassmorphism-inspired Streamlit dashboard for a seamless support experience.

---

## 🛠️ Tech Stack

- **LLM**: Gemini (via `google-generativeai`)
- **UI Framework**: Streamlit
- **Vector DB**: FAISS
- **Embeddings**: Sentence-Transformers (`all-MiniLM-L6-v2`)
- **Image Processing**: PIL
- **Backend**: Python 3.x

---

## ⚙️ Installation & Setup

1. **Clone/Navigate to the directory**:
   ```powershell
   cd "d:/programs/agents/24,7"
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure Environment**:
   Create a `.env` file (one has been pre-created for you) and add your API key:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

---

## 📖 Usage

### Launch the Dashboard
```powershell
streamlit run main.py
```

### Adding New Knowledge
To expand the agent's knowledge:
1. Drop `.txt` files containing FAQs or Documentation into the `knowledge/` directory.
2. Click **Reload Documentation 🔄** in the sidebar.

### Testing Escalation
If the agent cannot find a solution in the Knowledge Base or determines the issue is "Critical," it will suggest an **Escalation**. You can generate a formatted report for human agents directly from the UI.

---

## 📂 Project Structure

```text
24,7/
├── agent/
│   ├── brain.py            # LLM Logic & API orchestration
│   ├── kb_engine.py        # Vector search (FAISS) logic
│   ├── prompts.py           # Core system prompts
│   └── ticket_system.py    # Ticket & Escalation formatting
├── assets/
│   └── style.css           # Premium UI aesthetics
├── knowledge/              # Source text documents (FAQs)
├── main.py                 # Streamlit application entry
├── requirements.txt        # Python dependencies
└── .env                    # Configuration secrets
```

---

## 👤 Author
Designed as an intelligent, agentic solution for modern customer helpdesks.
