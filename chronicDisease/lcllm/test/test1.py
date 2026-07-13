


#%%
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain.messages import HumanMessage, SystemMessage, ToolMessage, AIMessage
import os
load_dotenv('D:\\Users\\hxj\\pycharmProject\\chronicDisease\\.env')

@tool
def get_weather(location: str) -> str:
    """
    Get the weather of given location
    Args: location: city name
    """
    return f"weather of {location} is rainy"

agent = create_agent(
    "deepseek-chat",
    tools=[get_weather]
)
print("agent is ready")
#%%
response = agent.invoke({
    "messages": [
        {"role": "user", "content": "what is the weather in beijing"}
    ]
})
for message in response['messages']:
    print(message.content)
    print("----------------------------")
#%%
target_content = response['messages'][-1].content
print(target_content)

