import math
from dataclasses import dataclass
from team import Team


@dataclass
class Location:
    well_id: int
    coordinates: list[int]
    min_workers_required: int
    required_equipment: str

    def time_cost_calculation(self, team: Team, speed: float) -> tuple:
        distance = math.dist(team.location, self.coordinates)
        time_cost = round(2 * (distance / speed), 2)

        return distance, time_cost
