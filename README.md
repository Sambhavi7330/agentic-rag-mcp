#  Agentic RAG Chatbot (MCP-Based Multi-Document QA)

##  Overview
This project implements an Agentic Retrieval-Augmented Generation (RAG) chatbot that answers queries from uploaded documents using MCP-based agent communication.

---

##  Key Features
- Multi-format support (PDF, DOCX, TXT)
- Agent-based architecture (Ingestion, Retrieval, LLM)
- MCP-style message passing
- FAISS vector search + Cross-Encoder reranking
- Multi-turn chat memory
- File-level querying (file1, file2)
- Graceful fallback if LLM fails

---

##  Setup Instructions

### 1. Clone repo
git clone https://github.com/Sambhavi7330/agentic-rag-mcp.git
cd agentic-rag-mcp

### 2. Create virtual env
python -m venv venv
venv\Scripts\activate

### 3. Install deps
pip install -r requirements.txt

### 4. Add .env
GROQ_API_KEY=your_api_key_here

### 5. Run
python app.py

### 6. Open
http://127.0.0.1:5000

---

##  Limitations
- In-memory FAISS (no persistence)
- Basic UI
- Limited reranking optimization
- No authentication

---

##  Project Structure
agents/
mcp/
utils/
vectorstore/
templates/
static/
app.py