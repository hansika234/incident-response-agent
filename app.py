import streamlit as st
from backend import process_incident, save_resolved_incident
from memory import load_incidents

st.set_page_config(
    page_title="Incident Response Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Incident Response Agent")
st.write("AI-powered IT incident analysis and resolution assistant.")

st.divider()

st.subheader("Describe Your IT Incident")

incident = st.text_area(
    "Enter your incident description:",
    placeholder="Example: Website server is not responding to users...",
    height=130
)

if st.button("Analyze Incident", type="primary"):
    if not incident.strip():
        st.warning("Please enter an incident description.")

    else:
        with st.spinner("AI is analyzing your incident and retrieving memories..."):
            result = process_incident(incident)

        if result["success"]:
            st.session_state["result"] = result
            st.success("Incident analyzed successfully!")

        else:
            st.error(result["error"])

if "result" in st.session_state:
    result = st.session_state["result"]

    st.divider()
    st.subheader("🤖 AI Incident Analysis")
    st.markdown(result["analysis"])

    # Separate local and Hindsight memories
    all_memories = result.get("similar_incidents", [])

    local_memories = [
        item for item in all_memories
        if item.get("source") != "Hindsight"
    ]

    hindsight_memories = [
        item for item in all_memories
        if item.get("source") == "Hindsight"
    ]

    st.divider()
    st.subheader("🧠 Hindsight Retrieved Memories")

    st.caption("Memories retrieved from your Hindsight Cloud memory bank.")

    if hindsight_memories:
        st.success(
            f"{len(hindsight_memories)} memories retrieved from Hindsight!"
        )

        for index, item in enumerate(hindsight_memories, start=1):
            with st.expander(f"Hindsight Memory {index}"):
                st.write(item.get("incident", "Memory details unavailable"))
                st.caption("Source: Hindsight Cloud")
    else:
        st.info("No matching Hindsight memories found.")

    st.divider()
    st.subheader("📚 Local Previous Incidents")

    if local_memories:
        for item in local_memories:
            with st.expander(item.get("incident", "Previous incident")):
                st.write(
                    "Root Cause:",
                    item.get("root_cause", "Not available")
                )
                st.write(
                    "Resolution:",
                    item.get("resolution", "Not available")
                )
                st.write(
                    "Similarity:",
                    item.get("similarity_score", "Not available")
                )
    else:
        st.info("No similar local incidents found.")

    st.divider()
    st.subheader("💾 Save Confirmed Resolution")

    root_cause = st.text_area("Confirmed Root Cause")
    resolution = st.text_area("Confirmed Resolution")

    if st.button("Save Resolved Incident"):
        save_result = save_resolved_incident(
            result["incident"],
            root_cause,
            resolution
        )

        if save_result["success"]:
            st.success(save_result["message"])

            st.write(
                "Saved to Local JSON:",
                save_result.get("local_saved", False)
            )

            st.write(
                "Saved to Hindsight:",
                save_result.get("hindsight_saved", False)
            )

            for warning in save_result.get("warnings", []):
                st.warning(warning)

        else:
            st.error(save_result["error"])

st.divider()
st.subheader("📋 Incident History")

history = load_incidents()

st.metric("Total Stored Incidents", len(history))

for item in history:
    with st.expander(item["incident"]):
        st.write("Root Cause:", item.get("root_cause", "Not available"))
        st.write("Resolution:", item.get("resolution", "Not available"))
        st.write("Status:", item.get("status", "Unknown"))

st.caption(
    "Incident Response Agent | Powered by Gemini AI and Hindsight Memory"
)