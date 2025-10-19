import math

from api.utils.map_service import get_route

def compute_trip_plan(data):
    start = data["current_location"]
    pickup = data["pickup_location"]
    dropoff = data["dropoff_location"]

    route_data = get_route(start, dropoff, waypoints=[pickup])
    total_distance = route_data["distance_m"] / 1000  # meters to km
    total_duration = route_data["duration_s"] / 3600  # seconds to hours
    
    ####################################################
    ## the rest of the computations can be added here ##
    ####################################################

    return {
        "summary": {
            "total_distance": round(total_distance, 4),
            "estimated_duration_hours": round(total_duration, 4)
        },
        "route": {
            "geometry": route_data["geometry"],
            "legs": route_data["legs"]
        },
        "metadata": {
            "cycle_used": data.get("cycle_used"),
            "unit_system": "imperial",
            "source": "internal_map_service"
        }
    }
