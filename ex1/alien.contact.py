from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from typing import Optional

BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"

class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"

class AlienContact(BaseModel):
    contact_id: str = Field(min_length=1, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1400)
    witness_count: int = Field(ge=1, le=1000)
    message_received: Optional[str] = Field(None, max_length=500)
    is_verified: bool = True

    @model_validator(mode='after')
    def validate_business_rules(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("contact_id must start with 'AC'")

        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact must be verified")

        if (self.contact_type == ContactType.TELEPATHIC and
                self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least 3 witnesses")

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) require a message")

        return self

def main() -> None:
    print(f"{BOLD}{BLUE}Alien Contact Log Validation{RESET}")
    print(f"{BLUE}{'=' * 38}{RESET}")

    try:
        valid_report = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type=ContactType.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli"
        )

        print(f"{GREEN}Valid contact report:{RESET}")
        print(f"ID: {valid_report.contact_id}")
        print(f"Type: {valid_report.contact_type.value}")
        print(f"Location: {valid_report.location}")
        print(f"Signal: {YELLOW}{valid_report.signal_strength}/10{RESET}")
        print(f"Duration: {valid_report.duration_minutes} minutes")
        print(f"Witnesses: {valid_report.witness_count}")
        print(f"Message: {BOLD}'{valid_report.message_received}'{RESET}\n")

    except Exception as e:
        print(f"{RED}Error during valid report creation: {e}{RESET}")

    print(f"{BLUE}{'=' * 38}{RESET}")

    print(f"{BOLD}Expected validation error:{RESET}")
    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime.now(),
            location="Unknown",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=5.0,
            duration_minutes=10,
            witness_count=1,  # Erreur ici
            is_verified=True
        )
    except (ValidationError, ValueError):
        print(f"{RED}Telepathic contact requires at least 3 witnesses{RESET}")

if __name__ == "__main__":
    main()