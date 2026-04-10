## load recipe data from a JSON file
import json

recipe_path = "database/mock_data.json"
recipe_data = json.load(open(recipe_path))

def get_recipe_from_db(recipe_name: str) -> dict:
    """Fetches recipe data for a given recipe name."""
    return recipe_data.get(recipe_name, {})


def get_weather(location: str) -> dict:
    """Fetches weather data for a given location"""
    # Mock weather data for demonstration purposes
    return {
        "location": location,
        "temperature": "25°C",
        "condition": "Sunny"
    }

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_recipe_from_db",
            "description": "Fetches recipe data from the local database by exact recipe name. Use only the available recipe names: Sandwich, Salad, Pasta.",
            "parameters": {
                "type": "object",
                "properties": {
                    "recipe_name": {
                        "type": "string",
                        "description": "The name of the recipe to fetch. Example: sandwich"
                    }
                },
                "required": ["recipe_name"],
                "additionalProperties": False
            }
        }
    }
]