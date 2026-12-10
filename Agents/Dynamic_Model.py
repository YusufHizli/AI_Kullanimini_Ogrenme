from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse


basic_model = ChatAnthropic(model="claude-haiku-4-5")
advanced_model = ChatAnthropic(model="claude-sonnet-4-6")

@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""
    message_count = len(request.state["messages"])

    if message_count > 10:
        # Use an advanced model for longer conversations
        model = advanced_model
    else:
        model = basic_model

    return handler(request.override(model=model))

agent = create_agent(
    model=basic_model,  # Default model,
    middleware=[dynamic_model_selection]
)


response = agent.invoke(
    {"messages": [{"role": "user", "content": "bacağım cok agrıyor ne yapmalıyım?"}]},
    
)

print(response)