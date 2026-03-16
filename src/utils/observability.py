from langfuse import Langfuse,get_client
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv
import os
import uuid

load_dotenv()

Langfuse(
    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
    secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
    host=os.getenv("LANGFUSE_BASE_URL"),
)

langfuse = get_client()
langfuse_handler = CallbackHandler()

def get_langfuse_config():
    config = {
        "callbacks": [langfuse_handler],
        "metadata": {
            "request_id": str(uuid.uuid4()),
            "service": "multi-agent-system",
            "env": "dev",
        },
        "tags": ["langgraph", "routing"],
    }

    return config
