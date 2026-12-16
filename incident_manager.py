import json
import os
from datetime import datetime

FILE_NAME = "incident_data.json"

def load_incidents():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_new_incident(incident, root_cause, resolution):
    incidents = load_incidents()

    new_record = {
        "id": max([item.get("id", 0) for item in incidents], default=0) + 1,
        "incident": incident,
        "root_cause": root_cause,
        "resolution": resolution,
        "status": "Resolved",
        "date": datetime.now().isoformat()
    }

    incidents.append(new_record)

    with open(FILE_NAME, "w") as file:
        json.dump(incidents, file, indent=4)

    return new_record

def display_incidents():
    incidents = load_incidents()

    for item in incidents:
        print(item)

if __name__ == "__main__":
    print("Previous Incident Records:")
    display_incidents()

    print("\nSaving a test incident...")

    result = save_new_incident(
        "Email service is not responding",
        "Email server service stopped",
        "Restarted the email service and checked connectivity"
    )

    print("Saved successfully!")
    print(result)