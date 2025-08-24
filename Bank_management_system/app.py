from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1906",
    database="bankdb"
)
cursor = db.cursor()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/balance", methods=["POST"])
def balance():
    name = request.form["name"]
    cursor.execute("SELECT balance FROM users WHERE name=%s", (name,))
    result = cursor.fetchone()
    if result:
        return render_template("balance.html", name=name, balance=result[0])
    return "User not found"

@app.route("/deposit", methods=["POST"])
def deposit():
    name = request.form["name"]
    amount = float(request.form["amount"])
    cursor.execute("UPDATE users SET balance=balance+%s WHERE name=%s", (amount, name))
    db.commit()
    return render_template("deposit.html", name=name, amount=amount)

@app.route("/withdraw", methods=["POST"])
def withdraw():
    name = request.form["name"]
    amount = float(request.form["amount"])
    cursor.execute("SELECT balance FROM users WHERE name=%s", (name,))
    result = cursor.fetchone()
    if result and result[0] >= amount:
        cursor.execute("UPDATE users SET balance=balance-%s WHERE name=%s", (amount, name))
        db.commit()
        return render_template("withdraw.html", name=name, amount=amount)
    return "Not enough balance or user not found"

if __name__ == "__main__":
    app.run(debug=True)
