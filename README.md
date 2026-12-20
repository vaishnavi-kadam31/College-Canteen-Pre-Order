# College Canteen Pre-Order System

A small Django mini project created for a college Git and GitHub case study.

## Features
- Display available food items and prices.
- Place a canteen pre-order with student details, quantity and pickup time.
- Show an order confirmation and total amount.
- Manage food items and orders through Django Admin.
- Store project data in an SQLite database.

## Technologies
- Python
- Django
- HTML and CSS
- SQLite
- Git and GitHub

## Requirements
- Python 3.10 or later
- Django

## Run the project on Windows
1. Extract the ZIP file and open the project folder in VS Code.
2. Open Terminal > New Terminal.
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create database tables:

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Create an admin account:

   ```bash
   python manage.py createsuperuser
   ```

7. Start the website:

   ```bash
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.
9. Open `http://127.0.0.1:8000/admin/` to add food items and manage orders.

## Suggested screenshots for the case study
1. Home page with the food menu.
2. Django Admin showing food items.
3. Pre-order form.
4. Order confirmation page.
5. GitHub repository showing the project files and README.

## Git commands
```bash
git init
git add .
git commit -m "Initial commit - College Canteen Pre-Order System"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your own repository URL.

## Learning project note
This is a basic demonstration project. It does not include online payments, student login, live stock management or automated order notifications. Use sample student details in screenshots; do not publish real private contact information.
## Project Update

The College Canteen Pre-Order system helps students order food online from the college canteen.

### Main Features
- Student registration and login.
- View available food items.
- Place food orders in advance.
- Manage and track orders.
- Simplify the canteen ordering process