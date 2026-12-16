from backend import process_incident

print("================================")
print(" INCIDENT RESPONSE AGENT")
print(" Full Backend Integration Test")
print("================================")

incident = "Website server is not responding to users"

print("\nCurrent Incident:")
print(incident)

print("\nProcessing incident...")

result = process_incident(incident)

if result["success"]:
    print("\nSUCCESS! Incident analyzed.")

    print("\nSimilar Previous Incidents:")
    for item in result["similar_incidents"]:
        print(item["incident"])

    print("\nAI ANALYSIS:")
    print(result["analysis"])

else:
    print("\nERROR:")
    print(result["error"])