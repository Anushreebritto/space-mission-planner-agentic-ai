import logging


class RiskAgent:
    def analyze_risks(self, mission):
        risks = []

        if mission.destination.lower() == "mars":
            risks.extend([
                "Radiation exposure",
                "Communication delay",
                "Psychological stress"
            ])

        if mission.fuel_required_kg > 50000:
            risks.append("High fuel mass increases launch risk")

        mission.risks = risks

        decision = "Analyzed mission risks"
        mission.decision_log.append(decision)

        mission.agent_reasoning["RiskAgent"] = (
            "Risks identified based on destination, fuel mass, "
            "and mission duration."
        )

        logging.info(decision)
        return mission
