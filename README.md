# Yokai-Watch-AI-Scout-Assistant

## Project Overview
This Retrieval Augmented Generation(RAG) Project is based on a tv show called Yokai Watch. This project acts as a chatbot for the user to ask questions about specific Yokai characters. The chatbot will generate information related to the specific Yokai character to the user.

## Project Structure

```text
yokai-rag-assistant/
│
├── data/
│   └── yokai_database.json    # Yokai knowledge base
│
├── ingestion/
│   ├── load_data.py           # Loads and preprocesses the JSON data
│   └── vector_store.py        # Builds and stores embeddings
│
├── rag/
│   ├── retriever.py           # Retrieves relevant yokai entries
│   └── generator.py           # Generates answers from retrieved context
│
├── app.py                     # Main application entry point
├── evaluate.py                # Evaluates retrieval/answer quality
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (API keys)
└── README.md
```

## RAG architecture diagram

![Architecture Image](images/RAGArchitecture.png)


## Technologies used

- Python
- LangChain
- ChromaDB
- Hugging Face embeddings
- Streamlit
- Git
- Github
- VSCode
- Retrieval Augmented Generation (RAG)

## Features

- Ask specific questions about the Yokai Watch characters through typing in the chatbot input box.
- Shows your chatbot conversation history.
- Chatbot produces AI-generated responses to answer a user's questions.


## What the application looks like

![Application Image](images/App.png)


## Evaluation Results of the LLM (Evaluated on testing dataset)

- Precision: 17.9%
- Recall: 59.5%
- Accuracy: 53.3%

## Installation Instructions

- Clone repository

```bash

git clone https://github.com/Rxv3640/Yokai-Watch-AI-Scout-Assistant.git

```

- Create a Virtual Environment (for Windows)

```bash

python -m venv venv

venv\Scripts\Activate.ps1

```

- Create a Virtual Environment (for macOs)

```bash

python -m venv venv

source venv/bin/activate

```


- Install dependencies

```bash

pip install -r requirements.txt

```

- Configure Environment Variables by creating an .env file in the root directory of the project and put a Google Gemini API Key.

```bash

GEMINI_API_KEY=api_key

```

- Run Application

```bash

streamlit run app.py

```
