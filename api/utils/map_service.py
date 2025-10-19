from dotenv import load_dotenv
import requests

import os

load_dotenv()

API_KEY = os.getenv("ORS_API_KEY")  # OpenRouteService API key
PROFILE = "driving-car"  # or "driving-hgv" for heavy goods vehicles
BASE_URL = "https://api.openrouteservice.org/v2/directions/{}".format(PROFILE)

def get_route(start_coords, end_coords, waypoints=None):
    """
    Calls the OpenRouteService API and returns route info.
    """
    coords = [[start_coords["lng"], start_coords["lat"]]]
    if waypoints:
        coords.extend([[wp["lng"], wp["lat"]] for wp in waypoints])
    coords.append([end_coords["lng"], end_coords["lat"]])

    payload = {
        "coordinates": coords,
        "format": "json",
        "instructions": True
    }

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(BASE_URL, json=payload, headers=headers)

    if not response.ok:
        raise Exception(f"Map API error: {response.status_code}, {response.text}")

    data = response.json()

    try:
        route = data["routes"][0]
        summary = route["summary"]
        segment = route["segments"][0]
        geometry = route["geometry"]
        return {
            "distance_m": summary["distance"],
            "duration_s": summary["duration"],
            "legs": segment["steps"],
            "geometry": geometry
        }

    except Exception as e:
        raise Exception(f"Error parsing route response: {e}\nRaw data: {data}")