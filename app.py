import os
from flask import Flask, render_template, request, redirect, url_for, flash
from mysql.connector import IntegrityError, Error
from dotenv import load_dotenv
from db import get_db

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-key-change-me")

def fetch_all(sql, params=()):
    conn = get_db()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def fetch_one(sql, params=()):
    result = fetch_all(sql, params)
    return result[0] if result else {}

def run_sql(sql, params=()):
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
    finally:
        cur.close()
        conn.close()

@app.errorhandler(Error)
def database_error(error):
    flash("Database error. Check that MySQL is running and your .env settings are correct.")
    app.logger.error("Database error: %s", error)
    return redirect(url_for("dashboard"))

@app.route("/")
def dashboard():
    stats = {
        "clients": fetch_one("SELECT COUNT(*) AS n FROM clients")["n"],
        "projects": fetch_one("SELECT COUNT(*) AS n FROM projects")["n"],
        "completed": fetch_one("SELECT COUNT(*) AS n FROM projects WHERE status='Completed'")["n"],
        "pending": fetch_one("SELECT COUNT(*) AS n FROM projects WHERE status IN ('Pending','On Hold')")["n"],
    }
    projects = fetch_all("""SELECT p.project_id, p.project_name, p.deadline, p.progress,
                                   p.status, c.client_name
                            FROM projects p JOIN clients c ON c.client_id=p.client_id
                            ORDER BY p.project_id DESC LIMIT 8""")
    return render_template("index.html", page="Dashboard", stats=stats, projects=projects)

@app.route("/clients", methods=["GET", "POST"])
def clients():
    if request.method == "POST":
        run_sql("""INSERT INTO clients(client_name,email,phone,company_name)
                   VALUES(%s,%s,%s,%s)""",
                (request.form["client_name"].strip(), request.form.get("email") or None,
                 request.form.get("phone"), request.form.get("company_name")))
        flash("Client added.")
        return redirect(url_for("clients"))
    data = fetch_all("SELECT * FROM clients ORDER BY client_id DESC")
    return render_template("index.html", page="Clients", clients=data)

@app.post("/clients/delete/<int:item_id>")
def delete_client(item_id):
    run_sql("DELETE FROM clients WHERE client_id=%s", (item_id,))
    flash("Client deleted.")
    return redirect(url_for("clients"))

@app.route("/projects", methods=["GET", "POST"])
def projects_page():
    if request.method == "POST":
        run_sql("""INSERT INTO projects
                   (client_id,project_name,description,start_date,deadline,budget,progress,status)
                   VALUES(%s,%s,%s,%s,%s,%s,%s,%s)""",
                (request.form["client_id"], request.form["project_name"].strip(),
                 request.form.get("description"), request.form.get("start_date") or None,
                 request.form.get("deadline") or None, request.form.get("budget") or 0,
                 request.form.get("progress") or 0, request.form.get("status") or "Pending"))
        flash("Project created.")
        return redirect(url_for("projects_page"))
    data = fetch_all("""SELECT p.*, c.client_name FROM projects p
                        JOIN clients c ON c.client_id=p.client_id
                        ORDER BY p.project_id DESC""")
    client_list = fetch_all("SELECT client_id,client_name FROM clients ORDER BY client_name")
    return render_template("index.html", page="Projects", projects=data, clients=client_list)

@app.post("/projects/delete/<int:item_id>")
def delete_project(item_id):
    run_sql("DELETE FROM projects WHERE project_id=%s", (item_id,))
    flash("Project deleted.")
    return redirect(url_for("projects_page"))

@app.route("/employees", methods=["GET", "POST"])
def employees():
    if request.method == "POST":
        run_sql("""INSERT INTO employees(employee_name,email,role,phone)
                   VALUES(%s,%s,%s,%s)""",
                (request.form["employee_name"].strip(), request.form.get("email") or None,
                 request.form.get("role"), request.form.get("phone")))
        flash("Employee added.")
        return redirect(url_for("employees"))
    data = fetch_all("SELECT * FROM employees ORDER BY employee_id DESC")
    return render_template("index.html", page="Employees", employees=data)

@app.post("/employees/delete/<int:item_id>")
def delete_employee(item_id):
    run_sql("DELETE FROM employees WHERE employee_id=%s", (item_id,))
    flash("Employee deleted.")
    return redirect(url_for("employees"))

@app.route("/assignments", methods=["GET", "POST"])
def assignments():
    if request.method == "POST":
        run_sql("""INSERT INTO project_assignments(project_id,employee_id,assigned_date)
                   VALUES(%s,%s,%s)""",
                (request.form["project_id"], request.form["employee_id"],
                 request.form.get("assigned_date") or None))
        flash("Employee assigned to project.")
        return redirect(url_for("assignments"))
    data = fetch_all("""SELECT a.assignment_id, p.project_name, e.employee_name, a.assigned_date
                        FROM project_assignments a
                        JOIN projects p ON p.project_id=a.project_id
                        JOIN employees e ON e.employee_id=a.employee_id
                        ORDER BY a.assignment_id DESC""")
    project_list = fetch_all("SELECT project_id,project_name FROM projects ORDER BY project_name")
    employee_list = fetch_all("SELECT employee_id,employee_name FROM employees ORDER BY employee_name")
    return render_template("index.html", page="Assignments", assignments=data,
                           projects=project_list, employees=employee_list)

@app.post("/assignments/delete/<int:item_id>")
def delete_assignment(item_id):
    run_sql("DELETE FROM project_assignments WHERE assignment_id=%s", (item_id,))
    flash("Assignment removed.")
    return redirect(url_for("assignments"))

@app.route("/payments", methods=["GET", "POST"])
def payments():
    if request.method == "POST":
        run_sql("""INSERT INTO payments(project_id,amount,payment_date,payment_status)
                   VALUES(%s,%s,%s,%s)""",
                (request.form["project_id"], request.form["amount"],
                 request.form.get("payment_date") or None,
                 request.form.get("payment_status") or "Pending"))
        flash("Payment recorded.")
        return redirect(url_for("payments"))
    data = fetch_all("""SELECT pay.*, p.project_name FROM payments pay
                        JOIN projects p ON p.project_id=pay.project_id
                        ORDER BY pay.payment_id DESC""")
    project_list = fetch_all("SELECT project_id,project_name FROM projects ORDER BY project_name")
    return render_template("index.html", page="Payments", payments=data, projects=project_list)

@app.post("/payments/delete/<int:item_id>")
def delete_payment(item_id):
    run_sql("DELETE FROM payments WHERE payment_id=%s", (item_id,))
    flash("Payment deleted.")
    return redirect(url_for("payments"))

if __name__ == "__main__":
    app.run(debug=True)
