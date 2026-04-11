## load recipe data from SQLite database
import sqlite3
import json
import os

db_path = os.path.join(os.path.dirname(__file__), "../../database/recipes.db")

def get_recipe_data(recipe_name: str) -> dict:
    """Fetches recipe data for a given recipe name from SQLite database"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT ingredients, price, spice_level FROM recipes WHERE recipe_name = ?", (recipe_name,))
        row = cursor.fetchone()
        conn.close()
        if row:
            ingredients, price, spice_level = row
            return {
                "ingredients": json.loads(ingredients),
                "price": price,
                "spice_level": spice_level
            }
        else:
            return {}
    except Exception as e:
        print(f"Database error: {e}")
        return {}

tools = [
    {"type": "function",
     "function": {
         "name": "get_recipe_data",
         "description": "Fetches recipe data for a given recipe name",
         "parameters": {
             "type": "object",
             "properties": {
                 "recipe_name": {
                     "type": "string",
                     "description": "The name of the recipe to fetch data for"
                    }
                },
             "required": ["recipe_name"],
             "additionalProperties": False
            }
        }
    }
]