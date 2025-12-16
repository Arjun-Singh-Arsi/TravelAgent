# Travel Planner CrewAI Project

## 📖 Overview

This project uses **CrewAI** to create an intelligent travel planner.
It takes a user's natural-language trip input and generates:

- Destination analysis
- Transportation & estimated costs
- Budget optimization
- Days itinerary suggestions

## 🧠 Tech Stack

- Python 3.10
- CrewAI
- Groq API
- SerperDevTool for web search
- Custom transportation cost estimator

## 🚀 Run Instructions

1. Create and activate virtual environment:

   ```bash
   conda create -n crewenv python=3.10
   conda activate crewenv
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:

   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and add your `GROQ_API_KEY` and `SERPER_API_KEY`.

4. Run script:

   ```bash
   python crew.py
   ```

   Enter travelling query
   For example: I live in Indore and planning a trip for khajurao for 5 days with 15000 Rupees.
