
from http.server import HTTPServer, BaseHTTPRequestHandler
import sqlite3
from urllib.parse import parse_qs
import json

def connect_db():
    return sqlite3.connect("students.db")

def create_table():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            department TEXT
        )
    """)
    con.commit()
    con.close()

class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/students":
            con = connect_db()
            students = con.execute(
                "SELECT * FROM students"
            ).fetchall()
            con.close()

            data = json.dumps(students).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(data)

        elif self.path.startswith("/delete/"):
            student_id = self.path.split("/")[-1]

            con = connect_db()
            con.execute(
                "DELETE FROM students WHERE id=?",
                (student_id,)
            )
            con.commit()
            con.close()

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Deleted")

        else:
            self.send_response(200)
            self.end_headers()
            with open("templates/index.html", "rb") as f:
                self.wfile.write(f.read())

    def do_POST(self):

        length = int(self.headers["Content-Length"])
        data = self.rfile.read(length).decode()
        form = parse_qs(data)

        name = form.get("name", [""])[0]
        email = form.get("email", [""])[0]
        department = form.get("department", [""])[0]

        con = connect_db()
        con.execute(
            "INSERT INTO students(name,email,department) VALUES(?,?,?)",
            (name, email, department)
        )
        con.commit()
        con.close()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"message":"Student added"}')

create_table()

server = HTTPServer(("localhost", 8000), MyServer)

print("Server running at http://localhost:8000")

server.serve_forever()
