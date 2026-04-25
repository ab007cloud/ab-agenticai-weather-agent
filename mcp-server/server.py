from fastmcp import FastMCP
from tools.weather import get_weather


server = FastMCP("Weather Agent MCP Server")

@server.tool()
def get_weather_tool(city: str) -> str:
    """
    Get the current weather for a given city.
    """
    return get_weather(city)

if __name__ == "__main__":
    server.run()

