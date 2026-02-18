from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
DATA_FILE = 'data.txt'

def load_data():
    if not os.path.exists(DATA_FILE): return []
    with open(DATA_FILE, 'r') as f:
        try: return json.load(f)
        except: return []

def save_data(todos):
    with open(DATA_FILE, 'w') as f:
        json.dump(todos, f, indent=4)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/todos', methods=['GET'])
def get_todos():
    return jsonify(load_data())

@app.route('/api/add', methods=['POST'])
def add_todo():
    data = request.json
    todos = load_data()
    # Create a unique ID using the current length
    new_id = max([t['id'] for t in todos], default=0) + 1
    new_todo = {
        "id": new_id,
        "task": data.get('task'),
        "category": data.get('category', 'General')
    }
    todos.append(new_todo)
    save_data(todos)
    return jsonify({"success": True})

@app.route('/api/delete/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todos = load_data()
    todos = [t for t in todos if t['id'] != todo_id]
    save_data(todos)
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(debug=True)