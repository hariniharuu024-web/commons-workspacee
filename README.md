# Commons Workspace – Coworking Space Management System

Django web application configured for **Neon cloud PostgreSQL**. You do not need to install PostgreSQL locally.

## Setup on Windows

1. Create a free project at [Neon](https://neon.tech/). In the Neon dashboard choose **Connect** and copy the PostgreSQL connection string. Keep it private.
2. Extract this ZIP and open the `coworking_project` folder in VS Code (the folder containing `manage.py`).
3. In the VS Code terminal run:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

4. Copy `.env.example` to a new file named `.env`. In `.env`, replace the example value after `DATABASE_URL=` with the full connection string from Neon. Save it. Do not share this file or connection string.
5. Run these commands one at a time:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python manage.py seed_data
   python manage.py createsuperuser
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/`. Staff admin: `http://127.0.0.1:8000/admin/`.

## Features

- Member registration, login, profile and dashboard
- Hot-desk bookings and private cabin rentals
- Conference-room bookings
- Internet plans and IT support tickets
- Cafeteria menu and food orders
- Django admin for staff

## Notes

- Internet access is required while the app uses Neon.
- The project uses PostgreSQL through `DATABASE_URL` and enforces SSL for the cloud connection.
- `.env` is excluded from Git and must remain private.
- The database starts fresh; existing SQLite data is not copied.
