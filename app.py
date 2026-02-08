import streamlit as st

from models.mission_data import MissionData
from agents.mission_agent import MissionAgent
from agents.fuel_agent import FuelAgent
from agents.crew_agent import CrewAgent
from agents.risk_agent import RiskAgent
from agents.coordinator import MissionCoordinator


st.set_page_config(
    page_title="🚀 Space Mission Planner",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 Space Mission Planner")
st.caption("Agentic AI-based mission planning system")

st.divider()

# User Inputs
destination = st.selectbox(
    "🌍 Choose Destination",
    ["Mars", "Moon", "LEO"]
)

mission_type = st.selectbox(
    "🛰️ Mission Type",
    ["Exploration", "Research", "Resupply"]
)

payload_weight = st.slider(
    "📦 Payload Weight (kg)",
    min_value=50,
    max_value=1000,
    step=50
)

if st.button("🧠 Plan Mission"):
    # Create mission
    mission = MissionData(
        destination=destination,
        mission_type=mission_type,
        payload_weight=payload_weight
    )

    # Agents
    coordinator = MissionCoordinator(
        mission_agent=MissionAgent(),
        fuel_agent=FuelAgent(),
        crew_agent=CrewAgent(),
        risk_agent=RiskAgent()
    )

    # Execute planning
    mission = coordinator.execute(mission)

    st.success("Mission planned successfully 🚀")

    # Display results
    st.subheader("📊 Mission Summary")
    st.text(mission.summary())

    st.subheader("🧠 Agent Decisions")
    for d in mission.decision_log:
        st.write("•", d)

    st.subheader("🤖 Agent Reasoning")
    for agent, reason in mission.agent_reasoning.items():
        st.write(f"**{agent}**: {reason}")
