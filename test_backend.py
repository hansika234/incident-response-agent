from backend import process_incident, save_resolved_incident

print("Testing Incident Response Agent...")

# Test incident analysis
result = process_incident(
    "Website server is not responding to users because of high traffic."
)

print("\nINCIDENT ANALYSIS RESULT:")
print(result)

# Test saving a confirmed incident
saved = save_resolved_incident(
    "Database server is not responding.",
    "Database connection limit reached.",
    "Checked active connections and adjusted connection capacity."
)

print("\nSAVE RESULT:")
print(saved)