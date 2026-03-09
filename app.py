from flask import Flask, render_template, request
from db import get_db_connection

app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == "POST":
        name = request.form["name"]
        salary = request.form["salary"]
        cursor.execute(

            "INSERT INTO employees (name, salary) VALUES (%s,%s)",
            (name, salary)

        )
        conn.commit()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    conn.close()

    return render_template("index.html", employees=employees)

 

if __name__ == "__main__":
    app.run(debug=True)