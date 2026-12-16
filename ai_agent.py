import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

def analyze_incident(incident, similar_incidents):

    previous_records = str(similar_incidents)

    prompt = f"""
    You are an IT Incident Response Assistant.

    Analyze the following IT incident.

    Current Incident:
    {incident}

    Similar Previous Incidents:
    {previous_records}

    Provide the following:

    1. Incident Category
    2. Severity (Low, Medium, High, or Critical)
    3. Possible Root Cause
    4. Recommended Resolution Steps
    5. Prevention Suggestions

    Give simple, clear and practical answers.
    Do not claim that a suggested fix has been performed.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text