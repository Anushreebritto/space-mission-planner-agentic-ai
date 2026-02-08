import logging


class MissionAgent:
    def plan_mission(self, mission):
        destination = mission.destination.lower()

        if destination == "mars":
            duration = 300
            reason = "Mars missions require long-duration interplanetary travel."
        elif destination == "moon":
            duration = 30
            reason = "Moon missions are short due to proximity."
        else:
            duration = 14
            reason = "Low Earth Orbit missions are typically short."

        mission.mission_duration_days = duration

        decision = f"Set mission duration to {duration} days for {mission.destination}"
        mission.decision_log.append(decision)

        mission.agent_reasoning["MissionAgent"] = reason

        logging.info(decision)
        return mission
