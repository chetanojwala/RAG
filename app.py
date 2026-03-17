import streamlit as st

st.title("TEST APP")
st.write("If you see this, Streamlit is working ✅")

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import streamlit as st

st.title("PDF RAG Chatbot")
st.write("Loading... please wait ⏳")

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

try:
    loader = PyPDFLoader("p_notes.pdf")  # FIXED PATH
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_documents(docs, embeddings)

    query = st.text_input("Ask a question")

    if query:
        results = db.similarity_search(query)
        st.write(results[0].page_content)

except Exception as e:
    st.error(e)
try:
    loader = PyPDFLoader("p_notes.pdf")
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_documents(docs, embeddings)

    query = st.text_input("Ask a question from the document")

    if query:
        results = db.similarity_search(query)
        st.write(results[0].page_content)

except Exception as e:
    st.error(f"Error occurred: {e}")