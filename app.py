
from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)
DATABASE = os.path.join(app.instance_path, 'ngo.db')

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def about():
    db = get_db()
    story = db.execute("SELECT content FROM our_story LIMIT 1").fetchone()
    values = db.execute("SELECT value FROM core_values").fetchall()
    programs = db.execute("SELECT name, description FROM programs").fetchall()
    team = db.execute("SELECT name, role, image_url FROM team_members").fetchall()
    return render_template("about.html", story=story, values=values, programs=programs, team=team)

if __name__ == "__main__":
    app.run(debug=True)
