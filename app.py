import streamlit as st
import sys
import os

# Ensure the current directory is in the path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from crew import run_trip_planner
except ImportError as e:
    st.error(f"Error importing crew: {e}")
    st.stop()

st.set_page_config(page_title="Personalized Travel Planner", page_icon="🌍", layout="wide")

# Custom CSS for a better look
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
    }
    .main {
        padding: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌍 AI Travel Planner")
st.markdown("---")

with st.sidebar:
    st.header("⚙️ Configuration")
    if os.getenv("GROQ_API_KEY") and os.getenv("SERPER_API_KEY"):
        st.success("API Keys Found ✅")
    else:
        st.error("Missing API Keys ❌")
        st.info("Please set GROQ_API_KEY and SERPER_API_KEY in your .env file.")
    
    st.markdown("### How it works")
    st.info(
        "This agent uses CrewAI to plan your perfect trip:\n"
        "1.  **Understand** your preferences.\n"
        "2.  **Research** destinations.\n"
        "3.  **Budget** the costs.\n"
        "4.  **Create** a day-by-day itinerary."
    )

st.subheader("Where do you want to go?")
user_input = st.text_area(
    "Describe your dream trip:",
    placeholder="Example: I live in Mumbai and want to visit Kyoto for 7 days in April with a budget of 2 Lakhs. I love nature and food.",
    height=150
)

if st.button("🚀 Plan My Trip"):
    if not user_input:
        st.warning("Please enter your trip details first.")
    else:
        if not (os.getenv("GROQ_API_KEY") and os.getenv("SERPER_API_KEY")):
             st.error("Please configure your API keys first.")
        else:
            with st.spinner("🤖 Agents are working... This might take a minute..."):
                try:
                    # Redirect stdout to capture agent logs if needed, 
                    # but for now we just wait for the result
                    result = run_trip_planner(user_input)
                    result = str(result) # Convert CrewOutput to string for regex
                    st.success("Trip successfully planned!")

                    # extract and display images
                    import re
                    # Regex to find all markdown images: ![AltText](URL)
                    images = re.findall(r'!\[.*?\]\((.*?)\)', result)
                    
                    if images:
                        st.markdown("## 📸 Destination Glimpse")
                        cols = st.columns(len(images)) # Create columns for each image
                        for idx, img_url in enumerate(images):
                            with cols[idx % len(cols)]: # Use modulo if more images than columns
                                st.image(img_url, use_container_width=True)
                        
                        # Remove images from text to avoid duplication
                        result = re.sub(r'!\[.*?\]\((.*?)\)', '', result) 
                    
                    st.markdown("---")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"An error occurred: {e}")

st.markdown("---")
st.caption("Powered by CrewAI & Groq")
