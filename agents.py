from crewai import Agent, LLM
import os
from tools import search_tool, image_search_tool

# Agents

llm = LLM(
    model="groq/llama-3.3-70b-versatile",   
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

travel_preference_agent = Agent(
    role= "You are a travel preference agent",
    goal= "understand user's need and prepare structured plan input",
    backstory= "An experinced travel assistant who extracts key info like destination, duration, and budget from the user query",
    llm= llm
)

destination_agent = Agent(
    role="Destination & Activity Expert",
    goal="Find real-time information about destinations, attractions, and travel details.",
    backstory="A travel specialist who uses live Google results to find current data like best places, weather, or events.",
    llm= llm,
    tools=[search_tool, image_search_tool],  
)

budget_agent = Agent(
    role= "Budget & Cost Aanalyst",
    goal= "Estimate and optimize total cost for the trip while staying within budget",
    backstory= "A finance-savvy travel consultant ensuring trips are affordable and balanced",
    llm= llm
)

itinerary_agent = Agent(
    role="Itinerary Builder",
    goal="Combine all information into a day-wise plan with estimated costs.",
    backstory="A creative trip planner who makes the final itinerary easy to read and follow.",
    llm= llm,
)