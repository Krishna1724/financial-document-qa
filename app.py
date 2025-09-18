import streamlit as st
import os
import pdfplumber
import pandas as pd
from chat_qa import chat_interface

st.title("Financial Document Q&A Assistant")

# Create data folder if it doesn't exist
if not os.path.exists("data"):
    os.makedirs("data")

uploaded_file = st.file_uploader("Upload PDF or Excel file", type=["pdf", "xlsx", "xls"])

def extract_financial_context(file_path, file_ext):
    if file_ext == "pdf":
        context = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                tables = page.extract_tables()
                for table in tables:
                    for row in table:
                        context += ", ".join(str(cell) for cell in row) + "\n"
        return context
    elif file_ext in {"xlsx", "xls"}:
        df = pd.read_excel(file_path)
        return df.to_csv(index=False)
    return ""

if uploaded_file:
    file_path = os.path.join("data", uploaded_file.name)
    # Save the uploaded file
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"File '{uploaded_file.name}' uploaded and saved successfully.")

    # Extract financial text context from file
    file_extension = uploaded_file.name.split(".")[-1].lower()
    financial_context = extract_financial_context(file_path, file_extension)
    
    st.markdown("### Extracted Financial Data Preview:")
    st.write(financial_context[:1000] + "...")  # Show snippet
    
    # Launch chat interface with Ollama integration
    chat_interface(financial_context)

else:
    st.info("Please upload a PDF or Excel file to get started.")
