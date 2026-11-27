from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum
from typing import Self


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def bussiness_rules(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC" '
                             '(Alien Contact)')
        if self.contact_type.value == "physical" and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type.value == "telepathic" and self.witness_count < 3:
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if self.signal_strength > 7 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def main() -> None:
    report = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime(2026, 3, 21, 11, 30, 0),
        contact_type=ContactType.radio,
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli"
    )

    print("Alien Contact Log Validation\n"
          "======================================\n"
          "Valid contact report:\n"
          f"ID: {report.contact_id}\n"
          f"Type: {report.contact_type.value}\n"
          f"Location: {report.location}\n"
          f"Signal: {report.signal_strength:.1f}/10\n"
          f"Duration: {report.duration_minutes} minutes\n"
          f"Witnesses: {report.witness_count}\n"
          f"Message: {report.message_received}\n")

    print("======================================\n"
          "Expected validation error:")

    try:
        report = AlienContact(
                contact_id="AC_2024_001",
                timestamp=datetime(2026, 5, 21, 9, 40, 0),
                contact_type=ContactType.telepathic,
                location="Area 51, Nevada",
                signal_strength=8.5,
                duration_minutes=45,
                witness_count=1,
                message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as error:
        print(error.errors()[0]['msg'].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
