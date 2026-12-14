# LaBov Coffee
----------------------------------------------------------
----------------------------------------------------------



Django web application for LaBov Coffee, Pastry & Bakery (Athens, since 2019).
It shows the cafe's menu and runs a small e-shop for LaBov merchandise
(t-shirts, hoodies, bottles, cups, keychains).
 
>Live site: https://sevboga05.pythonanywhere.com
Course: ITC4214 Internet Programming, The American College of Greece

Instructor: Dr. Mageiros Leonardos

# Features
- Home, About, Contact (form saved to the database) and Menu (from the database)
- E-shop catalogue with photos, browsing by category and sub-category
- Search by name and description, filters by color and price range
- Registration with validation, login / logout, profile and personal dashboard (orders, ratings, recently viewed)
- Shopping cart (session), checkout that saves orders and order items, order history, 24% VAT
- Ratings with stars, sent with the fetch API without reloading (for logged-in users only)
- Recommender based on viewed products, ratings (4-5 stars) and searches
- In-site administration: products (with photos), categories, sub-categories and users
- Roles: Administrators, Privileged Users, Users
- Analytics dashboard for administrators: JSON view, Chart.js charts, date and category filters
- Dark / light mode, custom 403, 404 and 500 pages
----------------------------------------------------------
# Technologies
Python, Django 5.2, SQLite, HTML, CSS, Bootstrap 5.3, Bootstrap Icons, JavaScript, Chart.js
Extra libraries (available at the file `requirements.txt`): Pillow, django-crispy-forms, crispy-bootstrap5, python-dotenv

# Installation
----------------------------------------------------------
>git clone https://github.com/sevboga/labov-coffee.git

>cd labov-coffee/labov
>python -m venv venv

>venv\Scripts\activate (Windows)

>source venv/bin/activate   (Linux / Mac)
----------------------------------------------------------
> pip install -r requirements.txt
----------------------------------------------------------
Copy `.env.example` to `.env` and fill in your own values:
----------------------------------------------------------

SECRET_KEY=(your-secret-key)

DEBUG=True

ALLOWED_HOSTS=127.0.0.1,localhost

# Database and demo data
----------------------------------------------------------
python manage.py migrate
python manage.py loaddata demo_data.json
python manage.py shell -c "exec(open('load_roles.py', encoding='utf-8').read())"
python manage.py createsuperuser

This loads 3 categories, 7 sub-categories, 23 products, the full menu and the 3 roles.
Product photos are in `media/img/eshop/`.

----------------------------------------------------------
# Run

>python manage.py runserver

Open locally: http://127.0.0.1:8000

----------------------------------------------------------
# Tests

>python manage.py test main
----------------------------------------------------------
10 automated tests: error pages, login protection, roles, checkout, ratings, search, registration, own data only, analytics.

----------------------------------------------------------
# Security measurements
- Secrets are located in `.env` (never in GitHub), `DEBUG=False` on the live site, HTTPS, `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`
- CSRF tokens on every form, Django ORM only (NO RAW SQL), template auto-escaping against XSS
- Role and permission checks on every admin page (403 even when typing the address)
- Hidden Django admin address, safe login redirects, users can only see and change their own data
----------------------------------------------------------
# Author 
Sava Boga

Please let me know if you have any suggestions: 
> s.boga@acg.edu 
----------------------------------------------------------

Thank you for reading this far! :)