from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional

BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"

class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def main() -> None:
    print(f"{BOLD}{BLUE}Space Station Data Validation{RESET}")
    print(f"{BLUE}{'=' * 40}{RESET}")
    
    try:
        iss = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
            notes="All systems nominal."
        )
        print(f"{GREEN}Valid station created:{RESET}")
        print(f"ID: {iss.station_id}")
        print(f"Name: {iss.name}")
        print(f"Crew: {iss.crew_size} people")
        print(f"Power: {YELLOW}{iss.power_level}%{RESET}")
        print(f"Oxygen: {YELLOW}{iss.oxygen_level}%{RESET}")
        print(f"Status: {GREEN if iss.is_operational else RED}{'Operational' if iss.is_operational else 'Down'}{RESET}\n")

    except Exception as e:
        print(f"{RED}Unexpected error: {e}{RESET}")

    print(f"{BLUE}{'=' * 40}{RESET}")
    
    print(f"{BOLD}Expected validation error:{RESET}")
    try:
        SpaceStation(
            station_id="BAD01",
            name="Ghost Ship",
            crew_size=50,  # Erreur ici
            power_level=10.0,
            oxygen_level=5.0,
            last_maintenance=datetime.now()
        )
    except ValidationError as e:
        print(f"{RED}Input should be less than or equal to 20{RESET}")
    except Exception as e:
        print(f"{RED}Other error: {e}{RESET}")


if __name__ == "__main__":
    main()