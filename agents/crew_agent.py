import logging


class CrewAgent:
    def assign_crew(self, mission):
        if mission.mission_duration_days > 200:
            crew = 6
            reason = "Long-duration missions require redundancy and rotation."
        else:
            crew = 3
            reason = "Short missions require minimal crew."

        mission.crew_size = crew

        decision = f"Assigned {crew} crew members"
        mission.decision_log.append(decision)

        mission.agent_reasoning["CrewAgent"] = reason

        logging.info(decision)
        return mission
