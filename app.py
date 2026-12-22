from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

PAGE = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: Arial, sans-serif; background: #f2f4f7; }
  .box { max-width: 420px; margin: 40px auto; padding: 24px;
         background: white; border-radius: 12px; }
  input { width: 100%; padding: 10px; margin-bottom: 8px;
          box-sizing: border-box; }
  button { padding: 8px 14px; border: none; border-radius: 6px;
           background: #2563eb; color: white; cursor: pointer; }
  ul { padding: 0; }
  li { display: flex; justify-content: space-between; align-items: center;
       padding: 10px 0; border-bottom: 1px solid #ddd; }
  li form { margin: 0; }
  li button { background: #dc2626; }
</style>

<div class="box">
  <h1>My Expense Tracker</h1>

  <form method="post" action="/add">
    <input name="name" placeholder="Expense name" required>
    <input name="amount" type="number" step="any" placeholder="Amount" required>
    <button>Add</button>
  </form>

  <ul>
    {% for id, name, amount in expenses %}
      <li>
        <span>{{ name }} - ₹{{ amount }}</span>
        <form method="post" action="/delete/{{ id }}">
          <button>Delete</button>
        </form>
      </li>
    {% endfor %}
  </ul>

  <h3>Total: ₹{{ total }}</h3>
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script>
  gsap.from(".box", { opacity: 0, y: 40, duration: 0.8 });
</script>
"""
def run(query, values=()):
    con = sqlite3.connect("expenses.db")
    rows = con.execute(query, values).fetchall()
    con.commit()
    con.close()
    return rows

run("""CREATE TABLE IF NOT EXISTS expenses
       (id INTEGER PRIMARY KEY, name TEXT, amount REAL)""")

@app.route("/")
def home():
    expenses = run("SELECT id, name, amount FROM expenses")
    total = sum(amount for id, name, amount in expenses)
    return render_template_string(PAGE, expenses=expenses, total=total)

@app.route("/add", methods=["POST"])
def add():
    run("INSERT INTO expenses (name, amount) VALUES (?, ?)",
        (request.form["name"], float(request.form["amount"])))
    return redirect("/")

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    run("DELETE FROM expenses WHERE id = ?", (id,))
    return redirect("/")

app.run(debug=True)