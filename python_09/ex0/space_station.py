#!/usr/bin/env python3

from datetime import datetime
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(
        ..., min_length=3, max_length=10,
        description="Unique station identifier (3-10 chars)"
    )
    name: str = Field(
        ..., min_length=1, max_length=50,
        description="Station name (1-50 chars)"
    )
    crew_size: int = Field(
        ..., ge=1, le=20,
        description="Number of crew members (1-20)"
    )
    power_level: float = Field(
        ..., ge=0.0, le=100.0,
        description="Power level percentage (0.0-100.0)"
    )
    oxygen_level: float = Field(
        ..., ge=0.0, le=100.0,
        description="Oxygen level percentage (0.0-100.0)"
    )
    last_maintenance: datetime = Field(
        ...,
        description="Date and time of last maintenance"
    )
    is_operational: bool = Field(
        default=True,
        description="Whether the station is operational"
    )
    notes: str | None = Field(
        default=None, max_length=200,
        description="Optional notes (max 200 chars)"
    )


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)

    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-03-15T10:30:00",
            notes="All systems nominal"
        )
        status = "Operational" if station.is_operational else "Offline"
        print("Valid station created:")
        print(f"  ID: {station.station_id}")
        print(f"  Name: {station.name}")
        print(f"  Crew: {station.crew_size} people")
        print(f"  Power: {station.power_level}%")
        print(f"  Oxygen: {station.oxygen_level}%")
        print(f"  Status: {status}")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "=" * 40)

    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="BAD01",
            name="Overcrowded Station",
            crew_size=25,
            power_level=50.0,
            oxygen_level=40.0,
            last_maintenance="2024-01-01T00:00:00",
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
