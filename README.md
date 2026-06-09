# 🤖 AI Customer Support Agent

An intelligent chatbot built using **Retrieval-Augmented Generation (RAG)** that answers customer questions from a knowledge base using vector similarity search and LLM generation.

## 🎯 Features

- **RAG Pipeline**: Retrieves relevant knowledge base documents and augments LLM prompts
- **Vector Search**: Uses FAISS for fast semantic similarity search
- **Free LLM**: Powered by Groq's Llama 3 (completely free)
- **Chat History**: Maintains conversation context
- **Streamlit UI**: Clean, user-friendly web interface

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| RAG Framework | LangChain |
| Vector Store | FAISS |
| Embeddings | HuggingFace (sentence-transformers) |
| LLM | Groq (Llama 3 8B) |
| UI | Streamlit |
| Environment | python-dotenv |

## 📋 How It Works

1. **Load Documents**: FAQ documents are loaded from `knowledge_base/faq.txt`
2. **Chunk Text**: Documents are split into smaller chunks (500 tokens with 50 overlap)
3. **Create Embeddings**: Chunks are converted to vectors using HuggingFace embeddings
4. **Vector Store**: Embeddings stored in FAISS for fast retrieval
5. **User Query**: When user asks a question, it's converted to a vector
6. **Retrieve**: Find top 3 most relevant chunks using cosine similarity
7. **Generate**: Send relevant chunks + query to Groq LLM
8. **Response**: LLM generates context-aware answer

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- Free Groq API key (from https://console.groq.com)

### Setup

1. **Clone and Navigate**
   ```bash
   cd ai-customer-support-agent
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Get Groq API Key**
   - Visit https://console.groq.com
   - Sign up (free)
   - Create API key from dashboard
   - Copy the key

5. **Create `.env` File**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=your_actual_key_here
   ```

6. **Run the App**
   ```bash
   streamlit run app.py
   ```

7. **Open in Browser**
   - Automatically opens at `http://localhost:8501`
   - Or manually navigate to it

## 💬 Example Queries

Try asking:
- "What are your working hours?"
- "How do I reset my password?"
- "What payment methods do you accept?"
- "How long does delivery take?"
- "What's your refund policy?"
- "Can I return a product?"

## 📁 Project Structure

```
ai-customer-support-agent/
│
├── knowledge_base/
│   └── faq.txt              ← Your company FAQ / docs
│
├── app.py                   ← Main Streamlit chat UI
├── rag_engine.py            ← RAG logic (LangChain + FAISS)
├── requirements.txt         ← Python dependencies
├── .env.example             ← Environment template
├── .gitignore               ← Git ignore file
└── README.md                ← This file
```

## 🔧 Customization

### Add More Knowledge Base Content
Edit `knowledge_base/faq.txt` and add Q&A pairs:
```
Q: Your question here?
A: Answer here.
```

### Change LLM Model
In `rag_engine.py`, modify the model name:
```python
llm = ChatGroq(
    model="llama3-70b-8192",  # Larger model
    # or "mixtral-8x7b-32768" for Mixtral
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3
)
```

### Adjust Temperature
Lower = more deterministic, Higher = more creative
```python
temperature=0.3  # 0.0 to 2.0
```

### Retrieve More/Fewer Documents
In `rag_engine.py`:
```python
retriever = vector_store.as_retriever(search_kwargs={"k": 5})  # Get top 5 instead of 3
```

## 📊 Performance

- **First Load**: ~15-30 seconds (loads embeddings model)
- **Subsequent Queries**: ~1-2 seconds (LLM response time)
- **Memory**: ~500MB RAM for embeddings + FAISS index

## ⚙️ Troubleshooting

### Issue: `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

### Issue: `No such file: knowledge_base/faq.txt`
Make sure you're running from the project root directory

### Issue: `GROQ_API_KEY not found`
- Check `.env` file exists
- Verify key is correct in `.env`
- Restart the app

### Issue: Slow responses
- Reduce model size: use `llama3-8b-8192` instead of `70b`
- Check internet connection
- Wait for Groq API rate limits to reset

## 🚢 Deployment

### Deploy to Streamlit Cloud (Free)

1. Push code to GitHub
2. Go to https://share.streamlit.io
3. Connect your GitHub repo
4. Select `app.py` as main file
5. Add secrets in Settings:
   ```
   GROQ_API_KEY = your_key_here
   ```
6. Deploy!

### Deploy with Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

## 📈 Next Steps

- Add multiple knowledge sources (PDFs, websites)
- Implement multi-language support
- Add feedback mechanism to rate answers
- Create analytics dashboard
- Add conversation summarization
- Implement memory for multi-turn conversations

## 📚 Learning Resources

- [LangChain Documentation](https://python.langchain.com/)
- [FAISS Guide](https://github.com/facebookresearch/faiss/wiki)
- [Groq API Docs](https://console.groq.com/docs)
- [Streamlit Docs](https://docs.streamlit.io/)
- [RAG Explained](https://www.promptingguide.ai/techniques/rag)

## 🏆 Resume Line

> **AI Customer Support Agent** | Python, LangChain, FAISS, Groq LLM, Streamlit
> Built an intelligent RAG-based chatbot that answers customer queries from knowledge base documents using vector similarity search and LLM generation. Deployed on Streamlit Cloud.

## 📄 License

MIT License - Feel free to use for personal or commercial projects

## 🤝 Contributing

Feel free to fork and submit pull requests for improvements!

## ❓ FAQ for This Project

**Q: Is this really free?**  
A: Yes! Groq offers free tier with generous limits (no credit card needed for signup).

**Q: Can I use OpenAI instead?**  
A: Yes, replace `ChatGroq` with `ChatOpenAI` in `rag_engine.py`, but you'll need to pay.

**Q: How do I add PDF support?**  
A: Install `pypdf` and use `PyPDFLoader` instead of `TextLoader`.

**Q: Can I use different embeddings?**  
A: Yes, try `OpenAIEmbeddings`, `HuggingFaceInstructEmbeddings`, etc.

**Q: How do I improve answer quality?**  
A: Better knowledge base content + optimized chunk size + better prompts

---

Made with ❤️ for aspiring AI engineers. Happy coding! 🚀
