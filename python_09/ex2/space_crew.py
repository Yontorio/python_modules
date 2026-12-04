#!/usr/bin/env python3

from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(
        ..., min_length=3, max_length=10,
        description="Member identifier (3-10 chars)"
    )
    name: str = Field(
        ..., min_length=2, max_length=50,
        description="Full name (2-50 chars)"
    )
    rank: Rank = Field(
        ..., description="Crew rank"
    )
    age: int = Field(
        ..., ge=18, le=80,
        description="Age in years (18-80)"
    )
    specialization: str = Field(
        ..., min_length=3, max_length=30,
        description="Area of expertise (3-30 chars)"
    )
    years_experience: int = Field(
        ..., ge=0, le=50,
        description="Years of experience (0-50)"
    )
    is_active: bool = Field(
        default=True,
        description="Whether the member is active duty"
    )


class SpaceMission(BaseModel):
    mission_id: str = Field(
        ..., min_length=5, max_length=15,
        description="Mission ID (5-15 chars, must start with 'M')"
    )
    mission_name: str = Field(
        ..., min_length=3, max_length=100,
        description="Mission name (3-100 chars)"
    )
    destination: str = Field(
        ..., min_length=3, max_length=50,
        description="Destination (3-50 chars)"
    )
    launch_date: datetime = Field(
        ..., description="Scheduled launch date and time"
    )
    duration_days: int = Field(
        ..., ge=1, le=3650,
        description="Mission duration in days (1-3650)"
    )
    crew: list[CrewMember] = Field(
        ..., min_length=1, max_length=12,
        description="Crew members (1-12)"
    )
    mission_status: str = Field(
        default="planned",
        description="Current mission status"
    )
    budget_millions: float = Field(
        ..., ge=1.0, le=10000.0,
        description="Budget in millions USD (1.0-10000.0)"
    )

    @model_validator(mode="after")
    def validate_mission_rules(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError(
                "Mission ID must start with 'M'"
            )

        leadership_ranks = {Rank.COMMANDER, Rank.CAPTAIN}
        has_leader = any(m.rank in leadership_ranks for m in self.crew)
        if not has_leader:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        if self.duration_days > 365:
            experienced = sum(
                1 for m in self.crew if m.years_experience >= 5
            )
            ratio = experienced / len(self.crew)
            if ratio < 0.5:
                raise ValueError(
                    "Long missions (> 365 days) require at "
                    "least 50% experienced crew (5+ years)"
                )

        inactive = [m.name for m in self.crew if not m.is_active]
        if inactive:
            raise ValueError(
                "All crew members must be active. "
                f"Inactive: {', '.join(inactive)}"
            )

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 41)

    commander = CrewMember(
        member_id="CMD001",
        name="Sarah Connor",
        rank=Rank.COMMANDER,
        age=45,
        specialization="Mission Command",
        years_experience=20,
    )
    lieutenant = CrewMember(
        member_id="LT002",
        name="John Smith",
        rank=Rank.LIEUTENANT,
        age=35,
        specialization="Navigation",
        years_experience=10,
    )
    officer = CrewMember(
        member_id="OFF003",
        name="Alice Johnson",
        rank=Rank.OFFICER,
        age=28,
        specialization="Engineering",
        years_experience=6,
    )

    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2025-06-15T09:00:00",
            duration_days=900,
            crew=[commander, lieutenant, officer],
            budget_millions=2500.0,
        )
        print("Valid mission created:")
        print(f"  Mission: {mission.mission_name}")
        print(f"  ID: {mission.mission_id}")
        print(f"  Destination: {mission.destination}")
        print(f"  Duration: {mission.duration_days} days")
        print(f"  Budget: ${mission.budget_millions}M")
        print(f"  Crew size: {len(mission.crew)}")
        print("  Crew members:")
        for member in mission.crew:
            print(
                f"    - {member.name} ({member.rank.value})"
                f" - {member.specialization}"
            )
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "=" * 41)
    print("Expected validation error (no leader):")

    try:
        SpaceMission(
            mission_id="M2024_MOON",
            mission_name="Lunar Survey",
            destination="Moon",
            launch_date="2025-01-10T06:00:00",
            duration_days=30,
            crew=[
                CrewMember(
                    member_id="CDT010",
                    name="Rookie One",
                    rank=Rank.CADET,
                    age=22,
                    specialization="Research",
                    years_experience=1,
                ),
                CrewMember(
                    member_id="OFF011",
                    name="Junior Officer",
                    rank=Rank.OFFICER,
                    age=26,
                    specialization="Communications",
                    years_experience=3,
                ),
                {
                    "member_id": "CDT012",
                    "name": "Second Rookie",
                    "rank": Rank.LIEUTENANT,
                    "age": 23,
                    "specialization":
                    "Engineering",
                    "years_experience": 2
                }
            ],
            budget_millions=500.0,
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
