#!/usr/bin/env python3

from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(
        ..., min_length=5, max_length=15,
        description="Contact ID (5-15 chars, must start with 'AC')"
    )
    timestamp: datetime = Field(
        ..., description="Date and time of the contact"
    )
    location: str = Field(
        ..., min_length=3, max_length=100,
        description="Location of the contact (3-100 chars)"
    )
    contact_type: ContactType = Field(
        ..., description="Type of contact"
    )
    signal_strength: float = Field(
        ..., ge=0.0, le=10.0,
        description="Signal strength on 0.0-10.0 scale"
    )
    duration_minutes: int = Field(
        ..., ge=1, le=1440,
        description="Duration in minutes (1-1440, max 24h)"
    )
    witness_count: int = Field(
        ..., ge=1, le=100,
        description="Number of witnesses (1-100)"
    )
    message_received: str | None = Field(
        default=None, max_length=500,
        description="Optional received message (max 500 chars)"
    )
    is_verified: bool = Field(
        default=False, description="Whether the contact is verified"
    )

    @model_validator(mode="after")
    def validate_contact_rules(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                "Contact ID must start with 'AC'"
            )

        if (
            self.contact_type == ContactType.PHYSICAL
            and not self.is_verified
        ):
            raise ValueError(
                "Physical contact reports must be verified"
            )

        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        if (self.signal_strength > 7.0 and not self.message_received):
            raise ValueError(
                "Strong signals (> 7.0) should include a received message"
            )

        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)

    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp="2024-07-20T03:14:00",
            location="Area 51, Nevada",
            contact_type=ContactType.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
            is_verified=True,
        )
        print("Valid contact report:")
        print(f"  ID: {contact.contact_id}")
        print(f"  Type: {contact.contact_type.value}")
        print(f"  Location: {contact.location}")
        print(f"  Signal: {contact.signal_strength}/10")
        print(f"  Duration: {contact.duration_minutes} minutes")
        print(f"  Witnesses: {contact.witness_count}")
        print(f"  Message: '{contact.message_received}'")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "=" * 38)
    print("Expected validation error (telepathic, < 3 witnesses):")

    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp="2024-08-01T22:00:00",
            location="Deep Space Relay Alpha",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=5.0,
            duration_minutes=10,
            witness_count=1,
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
