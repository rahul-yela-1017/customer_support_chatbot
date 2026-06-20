# AI Customer Support Chatbot

## Description

An AI-powered customer support chatbot that answers user queries using company FAQs and documentation. The chatbot uses a local LLM through Ollama and Retrieval-Augmented Generation (RAG) to provide accurate and contextual responses.

## Features

* Answer frequently asked questions
* Search FAQ and support documents
* Generate contextual responses
* Maintain conversation history
* Fully local AI model integration with Ollama
* Interactive web interface using Streamlit

## Technologies Used

* Python
* Streamlit
* Ollama
* LangChain
* ChromaDB

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Install and start Ollama:

   ```bash
   ollama pull llama3
   ollama serve
   ```

3. Run the application:

   ```bash
   streamlit run app.py
   ```

## Usage

Upload or store FAQ documents in the project directory. Ask questions through the chatbot interface, and the system retrieves relevant information from the knowledge base before generating a response.

## Outcome

Provides fast, accurate, and context-aware customer support using locally hosted AI models and company documentation.

