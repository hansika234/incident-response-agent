"""
Incident Response Agent
Python Backend with Hindsight Memory Integration
"""

from datetime import datetime


def validate_incident(description):
    """Check whether the incident description is valid."""

    if not isinstance(description, str):
        return False, "Incident must be text."

    description = description.strip()

    if len(description) < 10:
        return False, "Please enter at least 10 characters."

    if len(description) > 2000:
        return False, "Incident description is too long."

    return True, description


def process_incident(description):
    """
    1. Validate incident
    2. Retrieve local and Hindsight memories
    3. Send memories to AI
    4. Return analysis
    """

    valid, result = validate_incident(description)

    if not valid:
        return {"success": False, "error": result}

    incident = result

    try:
        from memory import search_similar_incidents
        from hindsight_memory import search_hindsight
        from ai_agent import analyze_incident

        # Search existing local JSON memory
        local_memories = search_similar_incidents(
            incident,
            top_k=3
        )

        # Search Hindsight memory
        hindsight_memories = search_hindsight(incident)

        # Combine both memory sources
        all_memories = (
            local_memories + hindsight_memories
        )

        # Send incident and memories to Gemini
        ai_result = analyze_incident(
            incident,
            all_memories
        )

        return {
            "success": True,
            "incident": incident,
            "similar_incidents": all_memories,
            "analysis": ai_result,
            "timestamp": datetime.now().isoformat()
        }

    except Exception as error:
        return {
            "success": False,
            "error": f"Incident processing failed: {error}"
        }


def save_resolved_incident(incident, root_cause, resolution):
    """Save confirmed incident details to local memory and Hindsight."""

    if not all(
        isinstance(value, str) and value.strip()
        for value in [incident, root_cause, resolution]
    ):
        return {
            "success": False,
            "error": "All incident details are required."
        }

    record = {
        "incident": incident.strip(),
        "root_cause": root_cause.strip(),
        "resolution": resolution.strip(),
        "status": "Resolved",
        "resolved_at": datetime.now().isoformat()
    }

    local_saved = False
    hindsight_saved = False
    errors = []

    # Save to existing JSON memory
    try:
        from memory import save_incident
        save_incident(record.copy())
        local_saved = True
    except Exception as error:
        errors.append(f"Local memory: {error}")

    # Save to Hindsight memory
    try:
        from hindsight_memory import save_to_hindsight
        save_to_hindsight(
            record["incident"],
            record["root_cause"],
            record["resolution"]
        )
        hindsight_saved = True
    except Exception as error:
        errors.append(f"Hindsight memory: {error}")

    if local_saved or hindsight_saved:
        return {
            "success": True,
            "message": "Incident saved.",
            "local_saved": local_saved,
            "hindsight_saved": hindsight_saved,
            "warnings": errors
        }

    return {
        "success": False,
        "error": "; ".join(errors)
    }


def get_backend_status():
    """Check backend status."""

    return {
        "status": "Running",
        "project": "Incident Response Agent",
        "module": "Python Backend with Hindsight"
    }