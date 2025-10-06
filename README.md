Smart Campus Django (clean DB)
=============================

How to run locally (clean DB):
1. Create a python virtual environment (recommended):
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Apply migrations and create a superuser (admin):
   python manage.py migrate
   python manage.py createsuperuser

4. Run the server:
   python manage.py runserver

5. Pages:
   - Student login: http://127.0.0.1:8000/student-login/
   - Admin dashboard (requires staff user): http://127.0.0.1:8000/admin-dashboard/
   - Django admin: http://127.0.0.1:8000/admin/

Notes:
- This project uses SQLite and starts with a clean DB. Create admin via createsuperuser.
- Admin users must be marked as staff (createsuperuser does this).
- From the Admin Dashboard, admins can create student accounts. Each student gets a unique code like STU-XXXXXX.
- Students login with that code to submit complaints.
