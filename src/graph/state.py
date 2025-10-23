from typing_extensions import TypedDict
from typing  import Dict


class State(TypedDict):
  input : str
  plan : list[str]
  research_data: Dict[str, str]
  final_report: str
