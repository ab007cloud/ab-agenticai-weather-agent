"""Weather tool for retrieving current weather information."""

import requests
from .geocoding import get_coordinates


def get_weather(city: str) -> str:
    """
    Get current weather for a given city.
    
    Args:
        city: City name
        
    Returns:
        Weather information string
    """
    coord_result = get_coordinates(city)
    if coord_result.get("error"):
        return f"Sorry, I can't find coordinates for {city}. {coord_result['error']}"
    
    lat = coord_result["lat"]
    lon = coord_result["lon"]
    city_name = coord_result["city_name"]
    
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        temp = data['current_weather']['temperature']
        return f"The current temperature in {city_name.title()} is {temp}°C."
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather data: {str(e)}"
    except KeyError:
        return f"Error parsing weather data for {city}."
    except Exception as e:
        return f"Unexpected error: {str(e)}"
