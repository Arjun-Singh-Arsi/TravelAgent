import signal
import threading

# Windows & Streamlit compatibility patch
# 1. Patch missing signals on Windows
for sig in ['SIGHUP', 'SIGTSTP', 'SIGCONT', 'SIGQUIT', 'SIGCHLD', 'SIGUSR1', 'SIGUSR2']:
    if not hasattr(signal, sig):
        setattr(signal, sig, 1)

# 2. Monkeypatch signal.signal to ignore "ValueError: signal only works in main thread"
#    This happens because Streamlit runs scripts in a separate thread, but libraries (like CrewAI/LiteLLM)
#    try to register signal handlers (like CTRL+C).
original_signal = signal.signal

def safe_signal(signalnum, handler):
    try:
        if threading.current_thread() is threading.main_thread():
             return original_signal(signalnum, handler)
    except ValueError:
        pass # Ignore signal registration errors in non-main threads
    return None

signal.signal = safe_signal


from crewai import Crew, LLM
from agents import travel_preference_agent, destination_agent, budget_agent, itinerary_agent
from tasks import travel_preference_task, destination_task, budget_task, itinerary_task
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="openai/gpt-oss-120b",  
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

crew = Crew(
    agents=[travel_preference_agent, destination_agent, budget_agent, itinerary_agent],
    tasks=[travel_preference_task, destination_task, budget_task, itinerary_task],
    llm=llm
)

def run_trip_planner(user_input):
    """
    Run the CrewAI travel planner with the given user input.
    Returns the result as a string.
    """
    result = crew.kickoff(inputs={"user_input": user_input})
    return result

if __name__ == "__main__":
    # user input
    user_input = input("Enter trip details:\n> ")
    
    # CrewAI workflow
    result = run_trip_planner(user_input)
    
    print("\n=== Final Trip Plan ===")
    print(result)
