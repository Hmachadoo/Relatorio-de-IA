from src.agents.planning_node import planning_node  
from src.agents.researcher_node import researcher_node 
from src.agents.writer_node import writer_node 
from langgraph.graph import StateGraph
from src.graph.state import State


graph_builder = StateGraph(State)

graph_builder.add_node("planning_node", planning_node)
graph_builder.add_node("researcher_node", researcher_node)
graph_builder.add_node("writer_node", writer_node )

graph_builder.set_entry_point("planning_node")

app = graph_builder.compile()