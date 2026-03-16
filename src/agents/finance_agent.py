import chromadb
from src.utils.retrieval_utils import similarity_search, document_loader
from src.utils.observability import langfuse
from src.utils.model_utils import llm
from langchain_core.prompts import ChatPromptTemplate

def finance(state):
    """Agente de Finanzas: recupera contexto financiero y genera respuesta con el LLM."""
    
    client = chromadb.PersistentClient(path="src/data/chroma_db")
    finance_collection = client.get_collection("finance_collection")
    
    with langfuse.start_as_current_observation(
        as_type="span",
        name="retrieval_finance",
        input={"user_query": state["user_input"],
                "collection": "finance_collection"
                },
    ) as retrieval_span:
        relevant_docs, metadata = similarity_search(
            finance_collection,
            state["user_input"],
            clean_text=False,
        )
        retrieval_span.update(
            output={
                "docs_found": len(relevant_docs),
                "metadata_found": len(metadata),
                "context_chars": len(relevant_docs),
            }
        )

    system_instructions = document_loader("src/prompts/finance_prompt.txt")
    
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_instructions),
        ("system", f"CONTEXTO RELEVANTE:\n{relevant_docs}"),
        ("user", "{input}")
    ])
    
    chain = prompt_template | llm
    response = chain.invoke({"input": state["user_input"]})

    return {"response": response.content}
