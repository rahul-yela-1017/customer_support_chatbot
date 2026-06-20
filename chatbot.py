import streamlit as st
import requests

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬", layout="wide")
st.title("💬 Company FAQ Assistant")
st.caption("Powered by TinyLlama + Vector Search")

# Load vector store with visible error messages
try:
    from vector_store import search_faqs, build_vector_store
    with st.spinner("Loading FAQ knowledge base..."):
        build_vector_store()
    st.success("Knowledge base loaded!")
except Exception as e:
    st.error(f"Vector store error: {e}")
    st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I can help with returns, shipping, refunds and more. What would you like to know?",
            "sources": []
        }
    ]

def ask_ollama(user_question, relevant_faqs, chat_history):
    context = "\n\n".join([
        f"Q: {faq['question']}\nA: {faq['answer']}"
        for faq in relevant_faqs
    ])

    history_text = ""
    for msg in chat_history[-6:]:
        role = "Customer" if msg["role"] == "user" else "Assistant"
        history_text += f"{role}: {msg['content']}\n"

    prompt = f"""You are a helpful customer support assistant.
Answer using ONLY the FAQ context below.
If the answer is not in the context, say "Please contact support@company.com"

FAQ CONTEXT:
{context}

CONVERSATION HISTORY:
{history_text}
Customer: {user_question}
Assistant:"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.3, "num_predict": 200}
            },
            timeout=60
        )
        return response.json()["response"].strip()
    except Exception as e:
        return f"Ollama error: {str(e)} — Make sure Ollama is running."

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("sources"):
            with st.expander("📚 Sources used"):
                for src in message["sources"]:
                    st.markdown(f"**Q:** {src['question']}  \n**Relevance:** {int(src['relevance']*100)}%")

# Chat input
if user_input := st.chat_input("Type your question here..."):
    st.session_state.messages.append({
        "role": "user", "content": user_input, "sources": []
    })

    with st.chat_message("user"):
        st.write(user_input)

    relevant_faqs = search_faqs(user_input, top_k=3)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask_ollama(
                user_input,
                relevant_faqs,
                st.session_state.messages[:-1]
            )
        st.write(answer)
        if relevant_faqs:
            with st.expander("📚 Sources used"):
                for src in relevant_faqs:
                    st.markdown(f"**Q:** {src['question']}  \n**Relevance:** {int(src['relevance']*100)}%")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": relevant_faqs
    })