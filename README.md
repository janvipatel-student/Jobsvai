
# JobsvaiPortal

A Django + SQLite starter recruitment portal with candidate and employer workflows.

## Requirements
- Python 3.10+
- pip

## Windows setup (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

Health API: http://127.0.0.1:8000/api/health/

## Main features included
- Candidate/employer registration and login
- Company profile creation
- Job posting and job listing/search
- Candidate resume upload
- Job applications and employer application review
- Django admin management
- DRF health endpoint
- SQLite database by default

## Notes
The SQLite database is created automatically by `migrate`.
Uploaded resumes are stored in `media/`.

This is a clean starter project; customize styling, validation, permissions, and production security before deployment.
