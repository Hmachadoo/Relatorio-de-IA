from src.graph.state import State
from langchain_core.prompts import ChatPromptTemplate
from config.models import get_llm
from langgraph.types import Command
from pydantic import BaseModel, Field

model = get_llm()

class PlanningTopics(BaseModel):
  topics : list[str] = Field(description="Defina 3 topicos importe")

def planning_node(state: State):

  print("Iniciando nó planejador")

  prompt = ChatPromptTemplate.from_messages([
  ("system",
   """
   Você é um Agente planejador de pesquisa.
   De acordo com a pergunta do usuário gera 3 topicos importa sobre o tema abordado.
   **APENAS** 3 topicos seguindo a descrição.
   """),
  ("human", "Pergunta do usuário {input}")
  ])

  llm_planning = prompt | model.with_structured_output(PlanningTopics)

  user_input = state['input']

  response = llm_planning.invoke({
      "input": user_input
      })

  plan = response.topics

  print("Planejador concluído !")
  return Command(
      goto = "researcher_node",
      update = {
          "plan" : plan
      }
  )