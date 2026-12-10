from langchain.agents.structured_output import ProviderStrategy
from pydantic import BaseModel
from langchain.agents import create_agent

class ContactInfo(BaseModel):
    name:str
    email:str
    phone:str

agent = create_agent(
    model="gpt-4.1",  #Claude kullanılmıyor bu kodda
    response_format=ProviderStrategy(ContactInfo)
)

result = agent.invoke({
    "messages" : [{"role": "user", "content": "Extract contact info from:"
    " John Doe, john@example.com, (555) 123-4567"}]
})

result["structured_response"]

