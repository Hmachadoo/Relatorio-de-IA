from config.models import get_tavily_client
from src.graph.state import State
from langgraph.types import Command

tavily = get_tavily_client()

def researcher_node(state: State):

    print("Iniciando nó de pesquisa")

    topics = state['plan']

    search_tool = tavily

    research_results = {}
    for topic in topics:
        print(f"Pesquisando sobre: '{topic}'...")
        result = search_tool.invoke({"query": topic})
        research_results[topic] = result



    print("Pesquisa concluída!")

    return Command(
        goto= "writer_node",
        update={
            "research_data": research_results
            }
    )