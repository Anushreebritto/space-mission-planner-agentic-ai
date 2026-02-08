import logging

from models.mission_data import MissionData
from agents.mission_agent import MissionAgent
from agents.fuel_agent import FuelAgent
from agents.crew_agent import CrewAgent
from agents.risk_agent import RiskAgent
from agents.coordinator import MissionCoordinator


def main():
    # Logging setup
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    # Initial mission input
    mission = MissionData(
        destination="Mars",
        mission_type="Exploration",
        payload_weight=300  # kg
    )

    # Initialize agents
    mission_agent = MissionAgent()
    fuel_agent = FuelAgent()
    crew_agent = CrewAgent()
    risk_agent = RiskAgent()

    # Coordinator controls execution
    coordinator = MissionCoordinator(
        mission_agent=mission_agent,
        fuel_agent=fuel_agent,
        crew_agent=crew_agent,
        risk_agent=risk_agent
    )

    # Run the mission planning process
    mission = coordinator.execute(mission)

    # Final mission summary
    print(mission.summary())

    # Decision log
    print("\n🧠 AGENT DECISION LOG")
    print("--------------------")
    for decision in mission.decision_log:
        print(f"- {decision}")

    # ✅ STEP 6: Agent reasoning (EXACT placement)
    print("\n🧠 AGENT REASONING")
    print("--------------------")
    for agent, reason in mission.agent_reasoning.items():
        print(f"{agent}: {reason}")


if __name__ == "__main__":
    main()
