from dataclasses import dataclass


@dataclass
class Team:
    name: str
    location: list[int]
    workers_count: int
    equipment_type: str

    def process_dispatch(self, locations: list, speed: float) -> None:
        print(
            f"{self.name} Analysis ("
            f"Workers: {self.workers_count}, Equip: {self.equipment_type}):"
        )

        lowest_time_cost = float("inf")
        dispatched_well = None

        for location in locations:
            distance, time_cost = location.time_cost_calculation(self, speed)
            output = (
                f"Well {location.well_id} "
                f"({location.required_equipment}, "
                f"Min {location.min_workers_required}):"
            )

            is_qualified = (
                self.workers_count >= location.min_workers_required
                and location.required_equipment == self.equipment_type
            )

            if not is_qualified:
                if location.required_equipment != self.equipment_type:
                    print(f"{output} Equipment mismatch.")
                elif location.min_workers_required > self.workers_count:
                    print(f"{output} Insufficient workers.")
                continue

            print(
                f"{output} Distance {distance:.2f} km. "
                f"Time Cost: {time_cost:.2f} hours."
            )

            if time_cost < lowest_time_cost:
                lowest_time_cost = time_cost
                dispatched_well = location

        if dispatched_well:
            print(
                f"{self.name} is dispatched to Well "
                f"{dispatched_well.well_id}. Location updated to "
                f"{dispatched_well.coordinates}.\n"
            )
            self.location = dispatched_well.coordinates
        else:
            print(f"{self.name} remains at base.\n")
