## 🚀 Quick Start Guide

### Prerequisites
- Python 3.10 or higher
- Git (for version control)
- Free Groq API key (no credit card needed!)

### ⚡ Fast Setup (5 minutes)

#### Step 1: Clone or Navigate to Project
```bash
cd c:\Projects\AI_Customer_Chat
```

#### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Get Free Groq API Key
1. Visit: https://console.groq.com
2. Sign up (free, no credit card needed)
3. Go to API Keys section
4. Create new API key
5. Copy it

#### Step 5: Create .env File
```bash
copy .env.example .env
```

Edit `.env` and replace:
```
GROQ_API_KEY=your_actual_key_here
```

#### Step 6: Run the App
```bash
streamlit run app.py
```

Browser opens at: `http://localhost:8501` 🎉

---

### 💬 Test It Out!

Try asking:
- "What are your working hours?"
- "How do I reset my password?"
- "What payment methods do you accept?"
- "How long does delivery take?"

---

### 📁 Project Structure

```
ai-customer-support-agent/
├── app.py                  ← Main Streamlit UI
├── rag_engine.py           ← RAG logic
├── requirements.txt        ← Dependencies
├── .env.example            ← Environment template
├── .gitignore              ← Git ignore
├── README.md               ← Full documentation
├── knowledge_base/
│   └── faq.txt            ← Your FAQ/knowledge base
└── venv/                   ← Virtual environment (not tracked)
```

---

### ❓ Common Issues & Fixes

**Issue: `ModuleNotFoundError`**
```bash
pip install -r requirements.txt
```

**Issue: `GROQ_API_KEY not found`**
- Make sure `.env` file exists
- Verify API key is correct
- Restart Streamlit app

**Issue: First run is slow**
- First time only! HuggingFace downloads embeddings model (~400MB)
- Subsequent runs are fast (~1-2 seconds)

**Issue: Torch installation fails**
- For CPU-only: `pip install faiss-cpu` (already included)
- For GPU: Use `faiss-gpu` instead

---

### 🔧 Customization

**Add More FAQ Content**
Edit `knowledge_base/faq.txt`:
```
Q: Your question?
A: Your answer here.
```

**Change LLM Model**
In `rag_engine.py`:
```python
model="llama3-70b-8192"  # Larger model
# or "mixtral-8x7b-32768"
```

**Adjust Answer Creativity**
In `rag_engine.py`:
```python
temperature=0.3  # 0 = deterministic, 2 = creative
```

---

### 🚀 Deployment Options

**Option 1: Streamlit Cloud (Free)**
1. Push to GitHub
2. Go to share.streamlit.io
3. Connect repo
4. Select app.py
5. Add GROQ_API_KEY to secrets

**Option 2: Docker**
```bash
docker build -t rag-chatbot .
docker run -e GROQ_API_KEY=your_key -p 8501:8501 rag-chatbot
```

---

### 📚 Tech Stack

| Component | Technology | Why |
|-----------|-----------|-----|
| RAG Framework | LangChain | Industry standard for RAG |
| Vector DB | FAISS | Fast, free, CPU-based |
| Embeddings | HuggingFace | Free, high quality |
| LLM | Groq (Llama 3) | Fast, free, no rate limits initially |
| UI | Streamlit | Simple, fast, beautiful |

---

### 🏆 Resume Line

**AI Customer Support Agent** — Python, LangChain, FAISS, Groq LLM, Streamlit  
Built an intelligent RAG-based chatbot that answers customer queries from knowledge base documents using vector similarity search and LLM generation.

---

### 🎓 Learning Resources

- [LangChain Docs](https://python.langchain.com/)
- [FAISS Guide](https://github.com/facebookresearch/faiss)
- [Groq API](https://console.groq.com/docs)
- [Streamlit Docs](https://docs.streamlit.io/)
- [RAG Explained](https://www.promptingguide.ai/techniques/rag)

---

### ❤️ Next Steps

1. ✅ Run locally
2. ✅ Test with different questions
3. ✅ Add more FAQ content
4. ✅ Deploy to Streamlit Cloud
5. ✅ Push to GitHub
6. ✅ Add to your portfolio!

Happy building! 🚀
