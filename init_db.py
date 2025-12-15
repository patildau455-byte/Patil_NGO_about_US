
import sqlite3
import os

db_path = "instance/ngo.db"
os.makedirs("instance", exist_ok=True)
conn = sqlite3.connect(db_path)
c = conn.cursor()

c.execute("CREATE TABLE IF NOT EXISTS our_story (id INTEGER PRIMARY KEY, content TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS core_values (id INTEGER PRIMARY KEY, value TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS programs (id INTEGER PRIMARY KEY, name TEXT, description TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS team_members (id INTEGER PRIMARY KEY, name TEXT, role TEXT, image_url TEXT)")

c.execute("INSERT INTO our_story (content) VALUES ('We are a passionate NGO dedicated to education, healthcare and empowerment.')")
c.executemany("INSERT INTO core_values (value) VALUES (?)",
              [('Integrity',), ('Inclusivity',), ('Empathy',), ('Transparency',)])

c.executemany("INSERT INTO programs (name, description) VALUES (?, ?)",
              [('Education Support','Free learning resources'),
               ('Health Camps','Rural health initiatives'),
               ('Women Empowerment','Skill development programs')])

c.executemany("INSERT INTO team_members (name, role, image_url) VALUES (?, ?, ?)",
              [('Founder Name','Founder','/static/images/team.png'),
               ('Coordinator','Program Head','/static/images/team.png')])

conn.commit()
conn.close()
print("Database initialized")
