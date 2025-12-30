# 🧬 Drug Discovery Agent API using Groq LLM

A FastAPI-based AI agent that answers scientific and pharmaceutical queries using Groq-hosted LLMs.  
This project demonstrates real-world usage of LLM APIs for drug discovery assistance.

---

## 🚀 Features
- FastAPI REST API
- Groq LLM integration (llama-3.1-8b-instant)
- Clean request/response schema
- Error handling with HTTP status codes
- Production-ready structure

---

## 🛠️ Tech Stack
- Python 3.11
- FastAPI
- Groq LLM API
- Uvicorn
- Pydantic
- HTTPX
- dotenv

---

## 📁 Project Structure

DRUG AGENT/
│
├── __pycache__/
├── .venv/
│
├── agent/
│   ├── scientific_tools/
│   │   ├── __init__.py
│   │   ├── durg_tools.py
│   │   ├── fact_checker.py
│   │
│   ├── llm_config.py
│   ├── main_agent.py
│   ├── mcp_router.py
│   ├── mcp_tools.py
│   ├── prompts.py
│   ├── schemas.py
│
├── .env
├── api_server.py
├── app.py
├── README.md
├── requirements.txt
│
├── test_groq.py
├── test_import.py
├── test_key.py
├── test_llm.py
---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/drug-discovery-agent.git
cd drug-discovery-agent
2️⃣ Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Configure Environment Variables
Create a .env file:
GROQ_API_KEY=your_groq_api_key_here
5️⃣ Run Server
uvicorn api_server:app --reload
🧪 API Usage
http://127.0.0.1:8000/docs
POST /ask
Json
{
  "query": "What are the side effects of Paracetamol?"
}
📤 Sample Response
Json
{
  "question": "What are the side effects of Paracetamol?",
  "answer": "Common adverse effects include..."
}