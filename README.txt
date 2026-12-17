CLIENT PROJECT TRACKING SYSTEM - SETUP

1. Install Python 3 and MySQL Server. Make sure the MySQL service is running.
2. Open MySQL Workbench, connect to your local server, open schema.sql and execute it.
3. Copy .env.example to a new file named .env. Set DB_PASSWORD to your MySQL root password.
4. Open this folder in VS Code and open Terminal.
5. Run:
   python -m venv venv
   venv\\Scripts\\activate
   pip install -r requirements.txt
   python app.py
6. Open http://127.0.0.1:5000 in your browser.

IMPORTANT:
- Workbench is only a database client; MySQL Server must be installed and running.
- Keep .env private. Do not upload it to GitHub.
- Features included: dashboard, client CRUD (create/read/delete), project create/read/delete,
  employee create/read/delete, project assignments create/read/delete, payment create/read/delete.
- Edit/update screens and authentication are not included in this MVP.
- Test with sample data before academic submission.
