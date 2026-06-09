import os
from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'), override=True)

import streamlit as st
from rag_engine import load_knowledge_base, create_vector_store, create_rag_chain, get_answer
import time

# Page configuration
st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .stTitle {
        text-align: center;
        color: #1f77b4;
    }
    .stCaption {
        text-align: center;
        font-size: 1.1em;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.title("🤖 AI Customer Support Agent")
st.caption("Ask me anything about our products and services!\nPowered by LangChain + FAISS + Groq LLM")

# Load RAG pipeline once (cached for performance)
@st.cache_resource
def load_pipeline():
    """Load knowledge base, create vector store, and initialize RAG chain"""
    try:
        print("\n" + "="*50)
        print("LOADING RAG PIPELINE")
        print("="*50)
        
        chunks = load_knowledge_base()
        vector_store = create_vector_store(chunks)
        chain = create_rag_chain(vector_store)
        
        print("="*50)
        print("✅ PIPELINE READY")
        print("="*50 + "\n")
        
        return chain
    except Exception as e:
        st.error(f"❌ Error loading pipeline: {str(e)}\n\nPlease check:\n1. .env file has GROQ_API_KEY\n2. knowledge_base/faq.txt exists")
        st.stop()

# Load the pipeline with spinner
with st.spinner("🔄 Loading knowledge base and initializing RAG pipeline..."):
    chain = load_pipeline()

st.success("✅ Knowledge base loaded! Ready to answer questions.")

# Chat history management
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input with chat interface
if prompt := st.chat_input("💬 Type your question here..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.write(prompt)
    
    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            # Get answer from RAG chain
            response = get_answer(chain, prompt)
            
            # Display response with animation effect
            st.write(response)
            
            # Add thinking time visualization
            time.sleep(0.3)  # Small delay for UX
    
    # Add assistant message to history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About This Chatbot")
    
    st.subheader("Technology")
    st.write("""
    - **Framework**: LangChain
    - **Vector DB**: FAISS
    - **LLM**: Groq (Llama 3 8B)
    - **UI**: Streamlit
    - **Embeddings**: HuggingFace
    """)
    
    st.subheader("How It Works")
    st.write("""
    1. Your question is converted to a vector
    2. Similar documents are found using FAISS
    3. Relevant context is sent to LLM
    4. LLM generates context-aware answer
    """)
    
    st.subheader("Quick Tips")
    st.write("""
    - Ask specific questions
    - The bot uses company FAQ
    - Answers are based on knowledge base
    """)
    
    if st.button("🔄 Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    st.caption("Made with ❤️ for customer support automation")
