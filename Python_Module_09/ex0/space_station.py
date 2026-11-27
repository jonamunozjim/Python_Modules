from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2024, 3, 15, 10, 30, 0)
    )

    print("Space Station Data Validation\n"
          "========================================\n"
          "Valid station created:\n"
          f"ID: {station.station_id}\n"
          f"Name: {station.name}\n"
          f"Crew: {station.crew_size} people\n"
          f"Power: {station.power_level:.1f}%\n"
          f"Oxygen: {station.oxygen_level:.1f}%"
          )
    if station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Non Operational")

    print("\n========================================\n"
          "Expected validation error:")
    try:
        _ = SpaceStation(
                station_id="ISS002",
                name="International Space Station 2",
                crew_size=42,
                power_level=98.5,
                oxygen_level=76.4,
                last_maintenance=datetime(2026, 3, 21, 11, 30, 0)
        )
    except ValidationError as error:
        print(error.errors()[0]['msg'])


if __name__ == "__main__":
    main()
