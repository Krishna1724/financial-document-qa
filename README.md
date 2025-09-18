# Financial Document Q&A Assistant

## Project Overview
This project is a web application built using Streamlit that allows users to upload financial documents (PDF or Excel) containing income statements, balance sheets, or cash flow statements. The app extracts meaningful financial data and supports an interactive question-answering chat interface powered by local Small Language Models (SLMs) using Ollama. Users can query the document using natural language to get accurate answers about revenue, expenses, profits, and other financial metrics.

---

## Features

- Upload PDF and Excel financial statements with various layouts.
- Extract text and numeric data from financial documents.
- Interactive chat-based Q&A system that understands user queries contextually.
- Local model deployment with Ollama for privacy and offline processing.
- Displays extracted financial data previews.
- Clean and responsive Streamlit UI with error handling and feedback.

---

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Ollama installed and running locally ([Download Ollama](https://ollama.com/download))

### Installation

1. Clone the repository:
    git clone <your-repo-url>
    cd finance_qa_app


2. Create and activate a virtual environment:
- Windows:
  ```
  python -m venv venv
  venv\Scripts\activate
  ```
- macOS/Linux:
  ```
  python3 -m venv venv
  source venv/bin/activate
  ```

3. Install Python dependencies:
  pip install -r requirements.txt


4. Start Ollama model server (keep running in separate terminal):
  ollama run mistral

5. Run the Streamlit app:
  streamlit run app.py
  

---

## Usage

1. Open your browser at `http://localhost:8501`.
2. Upload a financial PDF or Excel file.
3. View the extracted financial data preview in the app.
4. Ask questions about the financial information in the chat box.
5. Get accurate and interactive answers from the local model.

---

## Supported Document Types

- Income Statements
- Balance Sheets
- Cash Flow Statements

---

## Troubleshooting

- Ensure Ollama server is running (`ollama run mistral`) before starting the app.
- If chat responses don’t update, verify you have Streamlit version >= 1.10 installed.
- For issues with file uploads or parsing, check the document format and try sample templates.

---

## License

This project is open-source and available under the MIT License.

  


"# financial-document-qa" 
