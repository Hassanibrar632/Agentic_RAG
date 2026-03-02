import asyncio, sqlite3
from dotenv import load_dotenv
from utils import AGENT_SYS_PROMPT, create_embeddings, create_rag

# Load environment variables from .env file (API keys, etc.)
load_dotenv()

from llama_index.llms.openai import OpenAI
from llama_index.core.agent.workflow import FunctionAgent

# Global RAG query engine reference
rag = None

def rag_init():
    """Initialize the retrieval-augmented generation engine.

    This function embeds the documents located under the `data` folder and
    constructs the HyDE+RetrieverQueryEngine that will be used to answer
    policy/general information questions.
    """
    global rag
    nodes = create_embeddings("data")
    rag = create_rag(nodes)

# Tools that the FunctionAgent can call when handling user queries

def order_status(id: int) -> dict:
    """Tool: look up an order's status in the SQLite database.

    Parameters
    ----------
    id : int
        The numeric order ID to search for.

    Returns
    -------
    dict
        Dictionary with order details or an error message if not found.
    """
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE order_id=?", (id,))
    result = cursor.fetchone()
    conn.close()
    if result:
        return {"order_id": result[0], "status": result[1], "items": result[2]}
    else:
        return {"error": "Order not found"}

def rag_answer(query: str) -> str:
    """Tool: run a query through the RAG engine and return the generated text."""
    return rag.query(query)

def agent_init():
    """Perform one-time initialization of RAG and the agent workflow.

    This must be called before processing any queries. The workflow ties the
    tools together with a system prompt and an LLM instance.
    """
    rag_init()
    global workflow
    # Create the LLM that will power the agent (OpenAI GPT-4o-mini)
    llm = OpenAI(model="gpt-4o-mini")
    # FunctionAgent will automatically choose between the provided tools based
    # on the system prompt instructions contained in utils.AGENT_SYS_PROMPT.
    workflow = FunctionAgent(
        tools=[order_status, rag_answer],
        llm=llm,
        system_prompt=AGENT_SYS_PROMPT,
    )

async def agent_response(query: str, chat_history: list = None) -> str:
    """Query the agent with user input and optional chat history.

    Parameters
    ----------
    query : str
        The user's natural-language request.
    chat_history : list, optional
        Prior conversation messages (as ChatMessage objects).

    Returns
    -------
    str
        The agent's text response.
    """
    if chat_history is None:
        chat_history = []
    response = await workflow.run(user_msg=query, chat_history=chat_history)
    return response


if __name__ == "__main__":
    # simple CLI test when run as a script
    query = "What is the status of order 33445?"
    print(asyncio.run(agent_response(query)))
