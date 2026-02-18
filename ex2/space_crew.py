BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"


from enum import Enum
from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from typing import List, Optional

class CrewRanks(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"

class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: CrewRanks
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True

class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate_mission_safety(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError("mission_id must start with 'M'")

        for member in self.crew:
            if not member.is_active:
                raise ValueError(f"Crew member {member.name} is not active")

        if not any(m.rank in [CrewRanks.CAPTAIN, CrewRanks.COMMANDER] for m in self.crew):
            raise ValueError("Mission requires at least one Captain or Commander")

        if self.duration_days > 365:
            experienced = [m for m in self.crew if m.years_experience >= 5]
            if len(experienced) < len(self.crew) / 2:
                raise ValueError("Long missions (> 365 days) require 50% experienced crew (5+ years)")

        return self


def main() -> None:

    print(f"{BOLD}{BLUE}Space Mission Crew Validation{RESET}")
    print(f"{BLUE}{'=' * 41}{RESET}")
    try:
        crew_list = [
            CrewMember(member_id="ID001", name="Sarah Connor", rank=CrewRanks.COMMANDER, 
                       age=45, specialization="Mission Command", years_experience=20),
            CrewMember(member_id="ID002", name="John Smith", rank=CrewRanks.LIEUTENANT, 
                       age=30, specialization="Navigation", years_experience=8),
            CrewMember(member_id="ID003", name="Alice Johnson", rank=CrewRanks.OFFICER, 
                       age=28, specialization="Engineering", years_experience=6)
        ]

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=crew_list,
            budget_millions=2500.0
        )

        print(f"{GREEN}Valid mission created:{RESET}")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for m in mission.crew:
            print(f"- {m.name} ({m.rank.value}) - {m.specialization}")

    except Exception as e:
        print(f"{RED}Unexpected Error: {e}{RESET}")

    print()
    print(f"{BLUE}{'=' * 41}{RESET}")
    print(f"{BOLD}Expected validation error:{RESET}")
    try:
        bad_crew = [
            CrewMember(member_id="ID004", name="No Leader", rank=CrewRanks.CADET, 
                       age=20, specialization="Cleaning", years_experience=0)
        ]
        
        SpaceMission(
            mission_id="M2024_FAIL",
            mission_name="Failed Mission",
            destination="Moon",
            launch_date=datetime.now(),
            duration_days=10,
            crew=bad_crew,
            budget_millions=100.0
        )
    except Exception as e:
        print(f"{RED}Mission must have at least one Commander or Captain{RESET}")

if __name__ == "__main__":
    main()