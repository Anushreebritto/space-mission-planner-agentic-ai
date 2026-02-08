class MissionCoordinator:
    def __init__(self, mission_agent, fuel_agent, crew_agent, risk_agent):
        self.mission_agent = mission_agent
        self.fuel_agent = fuel_agent
        self.crew_agent = crew_agent
        self.risk_agent = risk_agent

    def execute(self, mission):
        mission = self.mission_agent.plan_mission(mission)
        mission = self.fuel_agent.estimate_fuel(mission)
        mission = self.crew_agent.assign_crew(mission)
        mission = self.risk_agent.analyze_risks(mission)

        return mission
