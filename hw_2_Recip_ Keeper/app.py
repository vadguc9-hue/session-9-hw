from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
FILE_PATH = 'recipes.txt'

# --- Helper Functions ---
def load_recipes():
    """Load recipes from the text file. Handles missing file error."""
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_recipes(recipes):
    """Save the list of recipes to the text file."""
    with open(FILE_PATH, 'w') as f:
        json.dump(recipes, f, indent=4)

# --- Routes ---
@app.route('/')
def index():
    query = request.args.get('search', '').lower()
    all_recipes = load_recipes()
    
    # Filter recipes if there is a search query
    if query:
        filtered = [r for r in all_recipes if query in r['name'].lower()]
    else:
        filtered = all_recipes
        
    return render_template('index.html', recipes=filtered, count=len(filtered))

@app.route('/add', methods=['POST'])
def add_recipe():
    name = request.form.get('name')
    ingredients = request.form.get('ingredients')
    instructions = request.form.get('instructions')

    # Basic Error Handling: Prevent empty entries
    if name and ingredients and instructions:
        recipes = load_recipes()
        new_recipe = {
            "id": len(recipes) + 1, # Simple ID for deletion
            "name": name,
            "ingredients": ingredients,
            "instructions": instructions
        }
        recipes.append(new_recipe)
        save_recipes(recipes)
    
    return redirect(url_for('index'))

@app.route('/delete/<int:recipe_id>')
def delete_recipe(recipe_id):
    recipes = load_recipes()
    # Keep all recipes EXCEPT the one with the matching ID
    updated_recipes = [r for r in recipes if r['id'] != recipe_id]
    save_recipes(updated_recipes)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)