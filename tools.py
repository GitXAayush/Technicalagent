from datetime import datetime
from geopy.distance import geodesic

def get_system_time(query):
    """Returns the current system date and time."""
    return str(datetime.now())

def calculate_geospatial_distance(tool_input: str):
    """
    Calculates the straight-line distance between two geographic coordinates.
    Input must be a string containing two comma-separated lat/long pairs separated by a semicolon.
    Example input: '19.0760,72.8777;21.1458,79.0882' (Mumbai to Nagpur)
    """
    try:
        # Split the string input into separate coordinates
        coord_strings = tool_input.split(";")
        lat1, lon1 = map(float, coord_strings[0].split(","))
        lat2, lon2 = map(float, coord_strings[1].split(","))

        point1 = (lat1, lon1)
        point2 = (lat2, lon2)

        # Calculate distance using geodesic mapping
        distance_km = geodesic(point1, point2).kilometers
        return f"The precise distance is {distance_km:.2f} kilometers."
    except Exception as e:
        return f"Error parsing coordinates. Ensure format is 'lat,lon;lat,lon'. Details: {e}"