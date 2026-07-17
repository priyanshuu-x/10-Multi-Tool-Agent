# =========================================================
# PROJECT 9 — Multi-Tool Agent
# Concepts: create_tool_calling_agent, AgentExecutor
# =========================================================

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_tool_calling_agent, AgentExecutor

# 1) Same style of tools as Project 8 - plain Python functions with clear docstrings
@tool
def calculator(expression: str) -> str:
    """Evaluate a basic math expression, e.g. '12 * 4 + 3'. Returns the result as a string."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city (mock data for demo purposes)."""
    fake_data = {
        "delhi": "32°C, sunny",
        "mumbai": "29°C, humid",
        "bangalore": "24°C, cloudy"
    }
    return fake_data.get(city.lower(), "Weather data not available for this city.")

@tool
def word_counter(text: str) -> str:
    """Count the number of words in a given piece of text."""
    return str(len(text.split()))

tools = [calculator, get_weather, word_counter]

llm = ChatOllama(model="llama3.2:latest", temperature=0)

# 2) Agent prompt needs a special "agent_scratchpad" placeholder.
#    This is where the agent's internal steps (tool calls + tool results so far) get inserted,
#    so the model can see what it has already done before deciding the NEXT step.
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant with access to tools. "
               "Use tools when needed to answer accurately, and combine multiple tools if the question requires it."),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")  # agent's own working notes go here
])

# 3) create_tool_calling_agent wires the model + tools + prompt into an "agent" -
#    something that can decide on a SEQUENCE of tool calls, not just one.
agent = create_tool_calling_agent(llm, tools, prompt)

# 4) AgentExecutor actually RUNS the agent: it repeatedly asks the agent "what next?",
#    executes whatever tool it picks, feeds the result back in, and loops until the agent
#    decides it has a final answer.
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)  # verbose=True prints each step

def run_agent():
    print("Multi-Tool Agent (type 'exit' to quit)\n")
    print("Try: 'What is 20 * 3, and what's the weather in Mumbai?'\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        result = agent_executor.invoke({"input": user_input})
        print(f"\nFinal Answer: {result['output']}\n")


run_agent()