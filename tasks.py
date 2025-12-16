from crewai import Task
from agents import (
    travel_preference_agent,
    destination_agent,
    budget_agent,
    itinerary_agent,
)


travel_preference_task = Task(
    description=(
        "You are given the user's travel query:\n\n"
        "{user_input}\n\n"
        "Extract and return a structured JSON object with these keys:\n"
        "- destination\n"
        "- duration_days (numeric)\n"
        "- budget_in_INR (integer)\n"
    ),
    agent=travel_preference_agent,
    expected_output="JSON with destination, duration_days, and budget_in_INR.",
    output_key="travel_preferences", 
)

destination_task = Task(
    description=(
        "Based on the extracted travel preferences, suggest top attractions, activities, "
        "and local experiences for the destination.\n"
        "ALSO, use the 'Image Search Tool' to find 3-5 high-quality images of the destination."
    ),
    agent=destination_agent,
    expected_output="A list of activities with descriptions AND a list of markdown images.",
    context=[travel_preference_task],  
)


budget_task = Task(
    description=(
        "Estimate total trip cost based on extracted preferences "
        "and stay within the user's budget."
    ),
    agent=budget_agent,
    expected_output="A breakdown of transport, stay, food, and activities cost.",
    context=[travel_preference_task],
)


itinerary_task = Task(
    description=(
        "Using the travel preferences, activities, and budget breakdown, "
        "create a detailed day-wise travel itinerary.\n\n"
        "IMPORTANT: The final output MUST start with the images provided by the destination agent.\n"
        "Arrange the images in a row or grid if possible (using markdown table syntax or just side-by-side).\n"
        "Then follow with the day-wise plan."
    ),
    agent=itinerary_agent,
    expected_output="A complete day-wise itinerary in natural language, starting with images.",
    context=[travel_preference_task, destination_task, budget_task],
)
