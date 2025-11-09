import os
import json
from team import Team
from location import Location


def optimize_drilling_dispatch():
    base_dir = os.path.dirname(__file__)
    config_path = os.path.join(base_dir, "config.json")
    with open(config_path, "r") as file:
        json_data = json.load(file)

    trip_speed = json_data["TRIP_SPEED_KMH"]

    teams = [
        Team(
            name=team["name"],
            location=team["location"],
            workers_count=team["workers_count"],
            equipment_type=team["equipment_type"],
        )
        for team in json_data["drilling_teams"]
    ]

    locations = [
        Location(
            well_id=location["well_id"],
            coordinates=location["coordinates"],
            min_workers_required=location["min_workers_required"],
            required_equipment=location["required_equipment"],
        )
        for location in json_data["well_locations"]
    ]

    for team in teams:
        team.process_dispatch(locations, trip_speed)


if __name__ == "__main__":
    optimize_drilling_dispatch()
