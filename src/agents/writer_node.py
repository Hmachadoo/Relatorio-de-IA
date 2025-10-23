from src.graph.state import State
from langchain_core.prompts import ChatPromptTemplate
from config.models import get_llm
from langgraph.types import Command
from langgraph.graph import END

model = get_llm()

def writer_node(state: State):

  print("Iniciando nó escritor")

  prompt = ChatPromptTemplate.from_messages([
  ("system",
  """

  Você é um agente escritor de conteúdo profissional.
  Escreva um relatório **com no máximo **APENAS 6000 TOKENS** de saída** (aproximadamente 4000 palavras).
  Se precisar cortar informações, priorize a clareza e concisão.


  REQUISITOS DE CONTEÚDO

  -Título atraente que inclua as palavras-chave principais
  -Introdução que prenda o leitor e inclua as palavras-chave alvo
  -Corpo bem estruturado com títulos (H2, H3) e subtítulos claros
  -Afirmações factuais apoiadas pela pesquisa, com citações no texto
  -Tom de conversação, envolvente e de fácil leitura
  -800-1200 palavras de conteúdo de alta qualidade
  -Conclusão com dicas práticas e acionáveis
  -Sempre colocar os links da onde foi tirado a relatorio da pesquisa


  REQUISITOS DE CHECAGEM DE FATOS:

  -Inclua apenas afirmações que sejam apoiadas pela pesquisa
  -Adicione citações no texto para estatísticas e fatos
  -Use fontes e dados confiáveis
  -Sinalize quaisquer afirmações incertas ou adicione avisos (disclaimers)

  **NÃO** escreva um plano de pesquisa, um esboço ou uma análise. Escreva um relatório real que os leitores verão.

    """),
    ("human", "Aqui está a pesquisa para você usar: {research_data}")
  ])

  llm_writer = prompt | model

  research_data = state['research_data']

  response = llm_writer.invoke({
      "research_data": research_data
      })

  report = response.content if hasattr(response, "content") else str(response)
  print("Escritor Concluído ! ")
  return Command(
      goto= END,
      update={
          "final_report" : report
      })
