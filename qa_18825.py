# QA-18825: test file for AI SAST on gpt-6-luna (dev). Safe to delete.
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def get_user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    # SQL injection: user input concatenated into the query
    rows = conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()
    return {"rows": rows}


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    # Command injection: user input passed to a shell
    return subprocess.check_output("ping -c 1 " + host, shell=True)
