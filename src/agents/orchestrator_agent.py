from src.utils.retrieval_utils import document_loader
from src.utils.model_utils import llm
from langchain_core.prompts import ChatPromptTemplate

def orchestrator(state):
    """Orquestador que decide el camino del flujo en LangGraph."""
    user_input = state["user_input"]
    system_prompt = document_loader("src/prompts/orchestrator_prompt.txt")
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "Pregunta: {input}")
    ])
    
    chain = prompt | llm
    result = chain.invoke({"input": user_input})
    category = result.content.strip().lower()

    return {"category": category}

