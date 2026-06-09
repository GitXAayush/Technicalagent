from langchain_ollama import ChatOllama
from langchain_core.tools import Tool
from langgraph.prebuilt import create_react_agent
# Import both tools
from tools import get_system_time, calculate_geospatial_distance

def create_agent_instance():
    llm = ChatOllama(model="llama3.2:1b", temperature=0)

    tools = [
        Tool(
            name="TimeTool",
            func=get_system_time,
            description="Use this tool ONLY when the user explicitly asks for the current date or time."
        ),
        Tool(
            name="DistanceCalculator",
            func=calculate_geospatial_distance,
            description="Use this tool to find the distance between two coordinates. Pass the input exactly as 'lat1,lon1;lat2,lon2'."
        )
    ]

    system_prompt = (
        "You are an advanced Geospatial Engineering Assistant. Answer questions cleanly. "
        "Use your assigned tools accurately when processing coordinate math or system timing queries."
    )

    return create_react_agent(llm, tools, prompt=system_prompt)