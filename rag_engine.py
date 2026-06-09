from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def load_knowledge_base(kb_path="knowledge_base/faq.txt"):
    """
    Load and split the FAQ document into chunks
    
    Args:
        kb_path: Path to knowledge base file
        
    Returns:
        List of document chunks
    """
    try:
        loader = TextLoader(kb_path)
        documents = loader.load()
        
        # Split documents into chunks for better context
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        chunks = splitter.split_documents(documents)
        print(f"✅ Loaded {len(chunks)} chunks from knowledge base")
        return chunks
    except FileNotFoundError:
        print(f"❌ Error: {kb_path} not found!")
        raise

def create_vector_store(chunks):
    """
    Convert text chunks into vectors using HuggingFace embeddings
    This creates a FAISS index for fast similarity search
    
    Args:
        chunks: List of document chunks
        
    Returns:
        FAISS vector store
    """
    print("🔄 Creating embeddings... (this may take a moment on first run)")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store = FAISS.from_documents(chunks, embeddings)
    print(f"✅ Vector store created with {len(chunks)} documents")
    return vector_store

def create_rag_chain(vector_store):
    """
    Create the RAG chain with Groq LLM
    
    Args:
        vector_store: FAISS vector store
        
    Returns:
        RetrievalQA chain
    """
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        raise ValueError(
            "❌ GROQ_API_KEY not found in .env file!\n"
            "Get one free from https://console.groq.com"
        )
    
    # Initialize Groq LLM (free, uses Llama 3)
    llm = ChatGroq(
        model="llama3-8b-8192",
        api_key=api_key,
        temperature=0.3  # Lower = more deterministic answers
    )
    
    # Create retriever that returns top 3 most relevant documents
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # Create RAG chain
    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # Simple concatenation of docs
        retriever=retriever,
        return_source_documents=False
    )
    print("✅ RAG chain created successfully")
    return chain

def get_answer(chain, question):
    """
    Get answer from RAG chain
    
    Args:
        chain: RetrievalQA chain
        question: User's question
        
    Returns:
        Answer string
    """
    try:
        result = chain.invoke({"query": question})
        return result["result"]
    except Exception as e:
        return f"❌ Error generating answer: {str(e)}"

if __name__ == "__main__":
    # Example usage
    print("Loading knowledge base...")
    chunks = load_knowledge_base()
    
    print("\nCreating vector store...")
    vector_store = create_vector_store(chunks)
    
    print("\nCreating RAG chain...")
    chain = create_rag_chain(vector_store)
    
    # Test the chain
    test_question = "What are your working hours?"
    print(f"\nTest Question: {test_question}")
    answer = get_answer(chain, test_question)
    print(f"Answer: {answer}")
