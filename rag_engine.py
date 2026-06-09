from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'), override=True)

def load_knowledge_base(kb_path="knowledge_base/faq.txt"):
    try:
        loader = TextLoader(kb_path)
        documents = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(documents)
        print(f"✅ Loaded {len(chunks)} chunks from knowledge base")
        return chunks
    except FileNotFoundError:
        print(f"❌ Error: {kb_path} not found!")
        raise

def create_vector_store(chunks):
    print("🔄 Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(chunks, embeddings)
    print(f"✅ Vector store created")
    return vector_store

def create_rag_chain(vector_store):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("❌ GROQ_API_KEY not found in .env file!\nGet one free from https://console.groq.com")

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=api_key,
        temperature=0.3
    )

    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    template = """You are a helpful customer support assistant. 
Use the following context to answer the question. If you don't know, say so.

Context:
{context}

Question: {question}

Answer:"""

    prompt = ChatPromptTemplate.from_template(template)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    print("✅ RAG chain created successfully")
    return chain

def get_answer(chain, question):
    try:
        result = chain.invoke(question)
        return result
    except Exception as e:
        return f"❌ Error generating answer: {str(e)}"