from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum
from typing import Self


class RankEnum(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: RankEnum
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
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def MissionValidationRules(self) -> Self:
        ranks: list[str] = []
        experienced_crew: int = 0
        all_active = True
        for item in self.crew:
            ranks.append(item.rank.value)
            if item.years_experience >= 5:
                experienced_crew += 1
            if not item.is_active:
                all_active = False

        # RAISE ERRORS
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')

        if "commander" not in ranks and "captain" not in ranks:
            raise ValueError('Must have at least one Commander '
                             'or Captain')
        if self.duration_days > 365 and experienced_crew/len(self.crew) < 0.5:
            raise ValueError('Long missions (> 365 days) need 50% '
                             'experienced crew (5+ years)')
        if not all_active:
            raise ValueError('All crew members must be active')
        return self


def main() -> None:
    crew_list: list[CrewMember] = [
        CrewMember(
            member_id="000",
            name="Sara Connor",
            rank=RankEnum.commander,
            age=38,
            specialization="Mission Command",
            years_experience=8,
            is_active=True
        ),
        CrewMember(
            member_id="001",
            name="John Smith",
            rank=RankEnum.lieutenant,
            age=42,
            specialization="Navigation",
            years_experience=6,
            is_active=True
        ),
        CrewMember(
            member_id="002",
            name="Alice Johnson",
            rank=RankEnum.officer,
            age=26,
            specialization="Engineering",
            years_experience=7,
            is_active=True
        ),
    ]

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        duration_days=900,
        launch_date=datetime(2026, 5, 21, 9, 42, 0),
        budget_millions=2500,
        crew=crew_list,
        mission_status="planned"
    )

    print("Space Mission Crew Validation\n"
          "=========================================\n"
          "Valid mission created:\n"
          f"Mission: {mission.mission_name}\n"
          f"ID: {mission.mission_id}\n"
          f"Destination: {mission.destination}\n"
          f"Duration: {mission.duration_days} days\n"
          f"Budget: ${mission.budget_millions}M\n"
          f"Crew size: {len(crew_list)}\n"
          f"Crew Members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) - "
              f"{member.specialization}")

    print("\n=========================================\n"
          "Expected validation error:")

    crew_list[0].rank = RankEnum.officer

    try:
        mission = SpaceMission(
                mission_id="M2024_MARS",
                mission_name="Mars Colony Establishment",
                destination="Mars",
                duration_days=900,
                launch_date=datetime(2026, 5, 21, 9, 42, 0),
                budget_millions=2500,
                crew=crew_list,
                mission_status="planned"
        )
    except ValidationError as error:
        print(error.errors()[0]['msg'].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
