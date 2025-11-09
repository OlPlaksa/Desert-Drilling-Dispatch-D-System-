Desert Drilling Dispatch (D³ System)Read the guideline before starting.The Central Refinery operates in the desert and must dispatch specialized drilling teams to remote well locations. The system must determine which well location a team should prioritize based on its suitability (manpower) and the time taken for the round trip.Since the terrain is flat, the only cost of a trip is the time taken for the round trip. The system must determine if a team is qualified to drill at a location and, if so, calculate the total time cost.The system uses a config.json file containing the following key data:TRIP_SPEED_KMH — The standard speed (in kilometers per hour) at which all teams travel across the desert.drilling_teams — A list of dictionaries with information about each available team.well_locations — A list of dictionaries detailing the requirements for each potential well.Teams Information:namelocation (Current location in the desert coordinates)workers_count (Number of workers in the team)equipment_type (e.g., 'Heavy Rig', 'Light Probe')Well Locations Information:well_idcoordinatesmin_workers_requiredrequired_equipmentWrite a function optimize_drilling_dispatch that doesn't take any arguments. This function should match each team with the most suitable and closest well location they are qualified for.Logic Rules:Qualification Check (Feasibility): A team can only take a job if:Its workers_count is $\ge$ the well's min_workers_required.Its equipment_type matches the well's required_equipment.Time Cost Calculation: The cost of the trip is the total time (in hours) for the round trip (to the location and back).$$\text{Time Cost (Hours)} = 2 \times \frac{\text{Distance (km)}}{\text{TRIP\_SPEED\_KMH}}$$Action: The team picks the single qualified well that has the lowest Time Cost (i.e., the closest well). If no wells are suitable, the team stays at base.Output: The system prints the analysis, the chosen action, and updates the team's location.Example Scenario:Assume TRIP_SPEED_KMH = 50 km/h.JSON// config.json:
{
    "TRIP_SPEED_KMH": 50.0,
    "drilling_teams": [
        {
            "name": "Team Alpha",
            "location": [0, 0],
            "workers_count": 8,
            "equipment_type": "Heavy Rig"
        },
        {
            "name": "Team Beta",
            "location": [10, 10],
            "workers_count": 3,
            "equipment_type": "Light Probe"
        }
    ],
    "well_locations": [
        {
            "well_id": 301,
            "coordinates": [30, 40],
            "min_workers_required": 7,
            "required_equipment": "Heavy Rig"
        },
        {
            "well_id": 302,
            "coordinates": [5, 15],
            "min_workers_required": 5,
            "required_equipment": "Light Probe"
        },
        {
            "well_id": 303,
            "coordinates": [1, 1],
            "min_workers_required": 2,
            "required_equipment": "Heavy Rig"
        }
    ]
}
# main.py: optimize_drilling_dispatch()

# Team Alpha Analysis (Workers: 8, Equip: Heavy Rig):
# Well 301 (Heavy Rig, Min 7): Distance 50.00 km. Time Cost: 2.00 hours.
# Well 302 (Light Probe): Equipment mismatch.
# Well 303 (Heavy Rig, Min 2): Distance 1.41 km. Time Cost: 0.06 hours.
# Team Alpha is dispatched to Well 303. Location updated to [1, 1].

# Team Beta Analysis (Workers: 3, Equip: Light Probe):
# Well 301 (Heavy Rig): Equipment mismatch.
# Well 302 (Light Probe, Min 5): Insufficient workers.
# Well 303 (Heavy Rig): Equipment mismatch.
# Team Beta remains at base.
Architecture Rules:The main.py module must contain only the optimize_drilling_dispatch function.You must create and use at least 2 additional modules (e.g., team.py, well.py, logistics_utils.py).Your project must use at least 2 classes.