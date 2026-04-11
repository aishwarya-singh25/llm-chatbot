import json
import sqlite3
import os

# Path to the JSON file
json_file = os.path.join(os.path.dirname(__file__), 'mock_data.json')
# Path to the SQLite database
db_file = os.path.join(os.path.dirname(__file__), 'recipes.db')

# Load data from JSON
with open(json_file, 'r') as f:
    data = json.load(f)

# Create SQLite database and table
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS recipes (
    recipe_name TEXT PRIMARY KEY,
    ingredients TEXT,
    price REAL,
    spice_level TEXT
)
''')

# Insert data
for recipe_name, details in data.items():
    ingredients_json = json.dumps(details['ingredients'])
    cursor.execute('''
    INSERT OR REPLACE INTO recipes (recipe_name, ingredients, price, spice_level)
    VALUES (?, ?, ?, ?)
    ''', (recipe_name, ingredients_json, details['price'], details['spice_level']))

# Commit and close
conn.commit()
conn.close()

print("Database migration completed. Created recipes.db with data from mock_data.json")