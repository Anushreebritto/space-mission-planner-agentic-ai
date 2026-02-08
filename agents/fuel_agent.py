import logging


class FuelAgent:
    def estimate_fuel(self, mission):
        destination = mission.destination.lower()

        if destination == "leo":
            base_fuel = 10000
        elif destination == "moon":
            base_fuel = 18000
        elif destination == "mars":
            base_fuel = 40000
        else:
            base_fuel = 25000

        fuel = base_fuel + (mission.payload_weight * 15)
        mission.fuel_required_kg = fuel

        decision = f"Estimated fuel as {fuel} kg"
        mission.decision_log.append(decision)

        mission.agent_reasoning["FuelAgent"] = (
            "Fuel estimated using destination-based base fuel "
            "and payload-dependent scaling."
        )

        logging.info(decision)
        return mission
