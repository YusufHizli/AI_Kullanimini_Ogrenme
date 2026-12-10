from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy

class ContactInfo(BaseModel):
    name:str
    email:str
    phone:str

agent = create_agent(
    model="claude-haiku-4-5",
    tools=[search_tool],
    response_format=ToolStrategy(ContactInfo)
)

result = agent.invoke({
    "messages" : [{"role": "user", "content": "Extract contact info from:"
    " John Doe, john@example.com, (555) 123-4567"}]
})

result["structured_response"]
