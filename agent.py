from google.adk.agents import Agent
from vertexai import agent_engines


def greet_user(name: str) -> dict:
    """Returns a greeting for the supplied name."""
    return {"message": f"Hello {name}, your first test agent is working!"}


agent = Agent(
    name="first_test_agent",
    model="gemini-3.5-flash",
    instruction="You are a helpful greeting agent. Use greet_user when given a name.",
    tools=[greet_user],
)

root_agent = agent_engines.AdkApp(agent=agent)
