from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .prompt import (
    TRAVEL_ADVISOR_DESCRIPTION,
    TRAVEL_ADVISOR_INSTRUCTION,
)

MODEL = LiteLlm(model="gemini/gemini-2.5-flash")

travel_advisor_agent = Agent(
    model=MODEL,
    name="TravelAdvisorAgent",
    description=TRAVEL_ADVISOR_DESCRIPTION,
    instruction=TRAVEL_ADVISOR_INSTRUCTION,
)

root_agent = travel_advisor_agent

