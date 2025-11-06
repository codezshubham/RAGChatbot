import os
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_community.document_loaders import PyPDFium2Loader  # <-- change loader

# -------------------------------
# Load ENV
# -------------------------------
load_dotenv()
groq_api_key_env = os.getenv("GROQ_API_KEY")

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="📄 Groq PDF Chatbot", layout="wide")
st.title("🤖 PDF Q&A Chatbot (Groq + LangChain + RAG)")
st.write("Upload a PDF and ask questions with conversational memory.")

with st.sidebar:
    st.header("⚙️ Settings")
    pdf = st.file_uploader("📄 Upload a PDF", type=["pdf"])
    user_api_key = st.text_input("🔑 Groq API Key (optional)", type="password")
    st.markdown("---")

# Use provided API key or fallback to .env
groq_api_key = user_api_key or groq_api_key_env
if not groq_api_key:
    st.error("❌ No Groq API key found. Set it in `.env` or enter it manually.")
    st.stop()

# Session Memory
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# PDF Processing
# -------------------------------
if pdf:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(pdf.read())
        pdf_path = tmp.name

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    vectorstore = Chroma.from_documents(chunks, embedding=embeddings)
    retriever = vectorstore.as_retriever()

    llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=groq_api_key)

    # Convert retrieved docs -> readable text
    def format_docs(docs):
        return "\n\n".join([d.page_content for d in docs])

    prompt = ChatPromptTemplate.from_template("""
            You are a helpful PDF assistant. Use ONLY the below context to answer.
            If the answer is not explicitly in the context, say: "I don't know."

            Context:
            {context}

            Question:
            {input}

            Answer:
            """)

    rag_chain = (
        RunnableParallel({
            "context": retriever | format_docs,
            "input": RunnablePassthrough(),
        })
        | prompt
        | llm
    )

    st.success("✅ PDF Processed! Ask questions below 👇")

    user_input = st.chat_input("Ask something about the PDF...")

    if user_input:
        response = rag_chain.invoke(user_input)
        answer = response.content

        st.session_state.history.append({"user": user_input, "bot": answer})

    # Display chat history
    for chat in st.session_state.history:
        st.chat_message("user").write(chat["user"])
        st.chat_message("assistant").write(chat["bot"])

else:
    st.info("👈 Upload a PDF to begin.")
