from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = 'data/plans.json'

@app.route("/")
def index():
    plans = load_plans()
    return render_template('index.html', plans=plans)

@app.route('/add', methods=['POST'])
def add_plan():
    task = request.form.get("task")
    time = request.form.get("time")
    if task and time:
        plans = load_plans()
        plans.append({'task': task, 'time': time})
        save_plans(plans)
    return redirect(url_for('index'))

@app.route('/delete/<int:index>', methods=['POST'])
def delete_plan(index):
    plans = load_plans()
    if 0 <= index < len(plans):
        plans.pop(index)
        save_plans(plans)
    return redirect(url_for('index'))

def load_plans():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_plans(plans):
    with open(DATA_FILE, 'w') as f:
        json.dump(plans, f, indent=4)

if __name__ == '__main__':
    app.run(debug=True)
