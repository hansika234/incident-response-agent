from ai_agent import analyze_incident

incident = "Website server is not responding."

similar_incidents = [
    {
        "incident": "Website server is down",
        "root_cause": "Server overloaded",
        "resolution": "Restarted the affected service"
    }
]

print("Testing Incident Response AI...")
result = analyze_incident(incident, similar_incidents)

print("\nAI ANALYSIS:")
print(result)