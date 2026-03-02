"""Flask backend server for the Agentic_RAG project.

This module exposes a single HTTP endpoint (/query) that accepts user
questions and returns responses from the agent implemented in Agent.py. The
agent is initialized when the server starts and uses a RAG pipeline plus a
database tool for order status lookups.
"""

from Agent import agent_response, agent_init
from flask import Flask, request, jsonify
from llama_index.core.llms import ChatMessage  # used to convert stored chat history
import asyncio

# create Flask application
app = Flask(__name__)


@app.route("/query", methods=["POST"])
def query():
    """Handle chat queries from the frontend.

    Expects a JSON payload with keys 'query' (string) and optionally
    'chat_history' (list of {role,content} pairs). Returns JSON containing
    'response'.
    """
    data = request.get_json()
    user_query = data.get("query")
    chat_history = data.get("chat_history", [])
    # Convert simple dicts into ChatMessage objects for the agent workflow
    chat_history = [ChatMessage(role=msg["role"], content=msg["content"]) for msg in chat_history]

    if not user_query:
        return jsonify({"error": "Query is required"}), 400

    # Run agent asynchronously (llm calls etc.)
    response = asyncio.run(agent_response(user_query, chat_history))
    # Log for debugging
    print(f"User query: {user_query}")
    print(f"Agent response: {response}")
    return jsonify({"response": str(response)}), 200


if __name__ == "__main__":
    # Initialize RAG and agent workflow before starting server
    agent_init()
    app.run(debug=True, port=5000)