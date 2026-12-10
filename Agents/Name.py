from langchain.agents import create_agent

agent = create_agent(
    model,
    tools,
    name="research_assistant"
)