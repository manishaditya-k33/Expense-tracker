from flask import Flask, request, redirect, render_template_string
import json
import os

app = Flask(__name__)

PAGE = """
<h1>My Expense Tracker</h1>

<form method="post" action="/add">
  <input name="name" placeholder="Expense name" required>
  <input name="amount" type="number" step="any" placeholder="Amount" required>
  <button>Add</button>
</form>

<ul>
  {% for name, amount in expenses %}
    <li>
      {{ name }} - {{ amount }}
      <form method="post" action="/delete/{{ loop.index0 }}" style="display:inline">
        <button>Delete</button>
      </form>
    </li>
  {% endfor %}
</ul>

<p>Total: {{ total }}</p>
"""

def load():
    if os.path.exists("expenses.json"):
        with open("expenses.json") as f:
            return json.load(f)
    return []

def save(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f)

@app.route("/")
def home():
    expenses = load()
    total = sum(amount for name, amount in expenses)
    return render_template_string(PAGE, expenses=expenses, total=total)

@app.route("/add", methods=["POST"])
def add():
    expenses = load()
    expenses.append([request.form["name"], float(request.form["amount"])])
    save(expenses)
    return redirect("/")

@app.route("/delete/<int:position>", methods=["POST"])
def delete(position):
    expenses = load()
    if position < len(expenses):
        expenses.pop(position)
        save(expenses)
    return redirect("/")

app.run(debug=True)