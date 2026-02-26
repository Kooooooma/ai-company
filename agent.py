import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from tools import multiply, get_weather
from langchain_core.messages import HumanMessage

load_dotenv()

# Define the tools
tools = [multiply, get_weather]

# Initialize the model
# Check if API key is present
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "your_openai_api_key_here":
    # If no key is provided, we still initialize the model object but it will fail on invocation
    # unless mocked.
    model = ChatOpenAI(api_key="mock_key", model="gpt-4o")
else:
    model = ChatOpenAI(model="gpt-4o")

# Create the agent
graph = create_react_agent(model, tools=tools)

def process_message(user_message: str) -> str:
    """
    Process a user message through the agent and return the response.
    """
    inputs = {"messages": [HumanMessage(content=user_message)]}
    try:
        response = graph.invoke(inputs)
        # The state has a key "messages". The last message should be the AI's response.
        messages = response["messages"]
        last_message = messages[-1]
        return last_message.content
    except Exception as e:
        return f"Error processing message: {str(e)}"

if __name__ == "__main__":
    # Test the agent locally
    user_input = "What is 5 times 8?"
    print(f"User: {user_input}")
    print(f"Agent: {process_message(user_input)}")
