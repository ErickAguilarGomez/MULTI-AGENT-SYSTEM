import sys
from typing import TypedDict

from src.agents.orchestrator_agent import orchestrator
from src.agents.tech_agent import tech
from src.agents.finance_agent import finance
from src.agents.hr_agent import hr
from src.utils.observability import get_langfuse_config
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    user_input: str
    category: str
    response: str


def route_from_category(state: AgentState) -> str:
  category = state.get("category", "hr")
  if category in {"technology", "finance", "hr"}:
    return category
  return "hr"



workflow = StateGraph(AgentState)

workflow.add_node("orchestrator", orchestrator)
workflow.add_node("technology", tech)
workflow.add_node("finance", finance)
workflow.add_node("hr", hr)

workflow.add_edge(START, "orchestrator")
workflow.add_conditional_edges(
  "orchestrator",
  route_from_category,
  {
    "technology": "technology",
    "finance": "finance",
    "hr": "hr",
  },
)
workflow.add_edge("technology", END)
workflow.add_edge("finance", END)
workflow.add_edge("hr", END)

app = workflow.compile()

if __name__ == "__main__":
  question = " ".join(sys.argv[1:]).strip()
  if not question:
    print("Please provide a question as a command-line argument.")
    sys.exit(1)

  user_input = {"user_input": question}
  final_state = app.invoke(user_input,config=get_langfuse_config())
  print(final_state["response"])
  print(f"Categoria: {final_state.get('category', 'N/A')} ,user_input: {final_state.get('user_input', question)}")