# ShopEasy — Django & Django REST Framework E-Commerce Backend

ShopEasy is a modular Django and Django REST Framework (DRF) e-commerce backend organized with a clean separation between project configuration (`config/`), domain applications (`apps/`), environment settings (`base.py`, `dev.py`, `prod.py`), and shared templates/static/media directories.

## Project Structure

```
shopeasy/
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── config/
│   ├── __init__.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   └── settings/
│       ├── __init__.py
│       ├── base.py
│       ├── dev.py
│       └── prod.py
├── apps/
│   ├── __init__.py
│   ├── accounts/
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── products/
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   └── orders/
│       ├── __init__.py
│       ├── apps.py
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       └── urls.py
├── media/
├── static/
└── templates/
    ├── 404.html
    └── products/
        ├── product_list.html
        └── product_detail.html

```

## Core Modules & Architecture

* **`config/settings/`**: Splits configuration into shared settings (`base.py`), local development (`dev.py`), and production overrides (`prod.py`), using `django-environ` to load secrets from `.env`.

* **`apps/accounts/`**: Custom `User` model (`AbstractUser` with email login), registration and profile endpoints, and JWT authentication via `djangorestframework-simplejwt`.

* **`apps/products/`**: `Category` and `Product` models, DRF viewsets (`IsAdminOrReadOnly`), HTML list/detail views, JSON detail endpoint, search endpoint, and a `POST`-only view.

* **`apps/orders/`**: `Order` and `OrderItem` models with atomic order creation (`transaction.atomic` and `select_for_update`) that validates product stock, deducts inventory, and computes order totals.

* **`templates/` & `static/`**: Project-level HTML templates (including `404.html` and product templates) and static/media asset directories.

## Setup & Installation (Windows PowerShell)

1. **Navigate to the project directory and create a virtual environment:**

   ```
   cd E:\Shopeasy_Django_System\shopeasy
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   
   ```

   *(If PowerShell blocks script execution, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` first.)*

2. **Create `.env` in the project root:**

   ```
   SECRET_KEY=django-insecure-replace-with-strong-random-key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   
   ```

3. **Install dependencies:**

   ```
   .\venv\Scripts\python.exe -m pip install --upgrade pip
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   
   ```

4. **Run system checks, migrations, and create a superuser:**

   ```
   .\venv\Scripts\python.exe manage.py check
   .\venv\Scripts\python.exe manage.py makemigrations accounts products orders
   .\venv\Scripts\python.exe manage.py migrate
   .\venv\Scripts\python.exe manage.py createsuperuser
   
   ```

5. **Start the development server:**

   ```
   .\venv\Scripts\python.exe manage.py runserver
   
   ```

## Key Endpoints

### Admin & HTML Product Views

* `GET /admin/` — Django Admin panel

* `GET /products/` — Product list HTML page (`products:product-list-html`)

* `GET /products/<int:pk>/` — Product detail HTML page (`products:product-detail-html`)

* `GET /products/<int:pk>/json/` — Product detail JSON endpoint (`products:product-detail-json`)

* `GET /products/search/?q=<term>` — Search query view (`products:product-search`)

* `POST /products/post-only/` — Restricted `POST`-only endpoint (`405 Method Not Allowed` for `GET`)

### REST API Endpoints

* `POST /api/accounts/register/` — Register a new user

* `POST /api/accounts/login/` — Obtain JWT access and refresh tokens

* `POST /api/accounts/token/refresh/` — Refresh JWT access token

* `GET, PATCH /api/accounts/profile/` — Retrieve or update authenticated user profile

* `GET, POST /api/products/categories/` & `/api/products/categories/<id>/` — Category CRUD (read public, write admin)

* `GET, POST /api/products/api/` & `/api/products/api/<id>/` — Product CRUD (read public, write admin)

* `GET, POST /api/orders/` & `/api/orders/<id>/` — Authenticated user order listing and creation

## Testing Custom `404.html`

1. Create `templates/404.html` at the project root.

2. In `config/settings/dev.py`, temporarily set `DEBUG = False` and `ALLOWED_HOSTS = ["*"]`.

3. Restart `runserver` and visit `http://127.0.0.1:8000/products/abc/` or `http://127.0.0.1:8000/nonexistent/`.

4. Restore `DEBUG = True` and `ALLOWED_HOSTS = ["localhost", "127.0.0.1"]` in `config/settings/dev.py` afterward.

## Git Workflow

```
git init
git add .
git commit -m "Initial ShopEasy Django project setup"

```