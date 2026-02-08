from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class MissionData:
    destination: str
    mission_type: str
    payload_weight: float

    mission_duration_days: int = 0
    fuel_required_kg: float = 0.0
    crew_size: int = 0
    risks: List[str] = field(default_factory=list)

    decision_log: List[str] = field(default_factory=list)

    # Agent explanations (why decisions were made)
    agent_reasoning: Dict[str, str] = field(default_factory=dict)

    def summary(self) -> str:
        return f"""
🚀 SPACE MISSION SUMMARY
------------------------
Destination      : {self.destination}
Mission Type     : {self.mission_type}
Payload Weight   : {self.payload_weight} kg
Mission Duration : {self.mission_duration_days} days
Fuel Required    : {self.fuel_required_kg} kg
Crew Size        : {self.crew_size}
Risks Identified : {', '.join(self.risks) if self.risks else 'None'}
"""
