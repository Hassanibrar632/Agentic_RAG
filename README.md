# Agentic_RAG

A minimal Retrieval-Augmented Generation (RAG) chat agent built with
Streamlit frontend, Flask backend and an OpenAI-powered LLM. It supports
order-status queries from a SQLite database and policy/general questions via a
RAG pipeline over local documents.

---

## 📁 Repository Structure

```
Agent.py               # core agent logic and tool definitions
backend.py             # Flask API exposing `/query` endpoint
database_init.py       # script to initialize SQLite orders database
main.py                # Streamlit chat interface
utils.py               # helper functions, embeddings and RAG builder
requirements.txt       # Python dependencies
data/                  # directory containing knowledge base files
    faq.txt             # sample policy/faq content used for RAG

``` 

---

## 🚀 Setup & Installation

1. **Clone the repository** (if not already done):
   ```bash
   git clone <repo-url> Agentic_RAG
   cd Agentic_RAG
   ```

2. **Create and activate a Python virtual environment** (recommended):
   ```bash
   python -m venv .venv
   .\\.venv\\Scripts\\activate   # Windows PowerShell / cmd
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file** at the project root containing OpenAI API key:
   ```text
   OPENAI_API_KEY=sk-...
   ```

5. **Initialize the database** (only once):
   ```bash
   python database_init.py
   ```
   This will generate `orders.db` with some sample orders.

6. **Prepare the RAG index** by ensuring there is at least one text file in
   `data/` (e.g. `faq.txt`). The index is automatically built when the agent
   starts.

---

## 🧠 How It Works

1. **Streamlit frontend (`main.py`)** displays a simple chat interface. When a
   user sends a message, the app POSTs it to the Flask backend and streams the
   response word-by-word for a typing effect.

2. **Flask backend (`backend.py`)** exposes a single route `POST /query`.
   Requests should include JSON with `query` (the user question) and an
   optional `chat_history` list of previous messages. The backend converts the
   history to `ChatMessage` objects and invokes the asynchronous `agent_response`
   function defined in `Agent.py`.

3. **Agent logic (`Agent.py`)** initializes two tools:
   - `order_status`: looks up order information in `orders.db` using
     SQLite. 
   - `rag_answer`: uses a RAG pipeline built with the `llama_index` library to
     answer policy/general questions from documents under `data/`.

   A `FunctionAgent` from `llama_index` wraps these tools along with a system
   prompt (`AGENT_SYS_PROMPT` in `utils.py`) that instructs the LLM when and
   how to call each tool.

4. **RAG pipeline (`utils.py`)**:
   - `create_embeddings` reads all files in `data/`, splits them into sentence
     nodes, and computes OpenAI embeddings (`text-embedding-3-large`).
   - `create_rag` builds a `HyDEQueryTransform` + `RetrieverQueryEngine` that
     performs retrieval over the vector store and synthesizes answers with
     `gpt-4o-mini`.

5. **Order database (`database_init.py`)** holds sample orders with status,
   delivery dates, cancellation/refund info, etc. The `order_status` tool
   queries this DB.

---

## 📡 API Endpoint

### `POST /query`

- **Description**: Send a user message plus optional chat history and receive
  the agent's reply.
- **Request JSON**:
  ```json
  {
    "query": "Where is my order 12345?",
    "chat_history": [
      {"role": "user", "content": "Hello"},
      {"role": "assistant", "content": "Hi, how can I help?"}
    ]
  }
  ```
- **Response JSON**:
  ```json
  {"response": "Your order 12345 has shipped and is expected on 2024-07-01."}
  ```

---

## 🛠️ Models & Libraries Used

- **OpenAI models**
  - `gpt-4o-mini` for generation
  - `text-embedding-3-large` for vector embeddings
- **Libraries**
  - `streamlit` (frontend)
  - `flask` (API server)
  - `llama_index` (RAG, FunctionAgent)
  - `sqlite3` (order database)
  - `dotenv` (load `.env`)

All required packages are listed in `requirements.txt`.

---

## 🧩 Code Overview & Comments

Each Python module includes inline comments explaining its purpose and the
roles of functions. Key points:

- `main.py`: chat UI logic with streaming of backend responses.
- `backend.py`: translates HTTP requests into agent calls.
- `Agent.py`: defines tools, initializes RAG, and provides the async
  `agent_response` method used by the backend.
- `utils.py`: system prompt and RAG builder helpers.
- `database_init.py`: sets up SQLite schema and sample data.

The codebase is intentionally small and commented to help developers
understand and extend the functionality.

---

## 📝 Running the Project

1. Start the backend:
   ```bash
   python backend.py
   ```
   (It will automatically call `agent_init` and listen on port 5000.)

2. In a separate terminal, run the Streamlit frontend:
   ```bash
   streamlit run main.py
   ```

3. Open the Streamlit URL shown in the terminal (usually
   `http://localhost:8501`) to interact with the chatbot.

Alternatively, you can test the API directly using `curl` or Postman against
`http://localhost:5000/query`.

---

## 🧪 Testing & Extending

- Add more documents to `data/` to expand the knowledge base.
- Populate `orders.db` with real records or connect to another database.
- Modify `AGENT_SYS_PROMPT` to change routing logic or add new tools.

---

## ✅ Notes & Next Steps

- Ensure your OpenAI API key has access to the specified models.
- The current architecture is lightweight and suitable for prototyping.
- You may deploy the Flask server to a production environment and
  containerize the app if needed.

Happy hacking! 🎉
