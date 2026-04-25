"""Geocoding tool for retrieving coordinates from city names."""

import requests


def get_coordinates(city: str) -> dict:
    """
    Get latitude and longitude coordinates for a given city.
    
    Args:
        city: City name to geocode
        
    Returns:
        Dictionary with keys: lat, lon, city_name, error
    """
    try:
        url = f"https://nominatim.openstreetmap.org/search"
        params = {
            "q": city,
            "format": "json",
            "limit": 1
        }
        
        headers = {
            "User-Agent": "weather-agent/1.0"
        }
        
        response = requests.get(url, params=params, headers=headers, timeout=5)
        response.raise_for_status()
        results = response.json()
        
        if not results:
            return {
                "error": f"City '{city}' not found",
                "lat": None,
                "lon": None,
                "city_name": city
            }
        
        result = results[0]
        return {
            "lat": float(result["lat"]),
            "lon": float(result["lon"]),
            "city_name": result.get("name", city),
            "error": None
        }
        
    except requests.exceptions.RequestException as e:
        return {
            "error": f"Failed to fetch coordinates: {str(e)}",
            "lat": None,
            "lon": None,
            "city_name": city
        }
    except Exception as e:
        return {
            "error": f"Error parsing coordinates: {str(e)}",
            "lat": None,
            "lon": None,
            "city_name": city
        }
