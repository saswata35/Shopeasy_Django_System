# ShopEasy — Modular Django E-Commerce & API System

**ShopEasy** is a modular Django web application combining server-rendered **Bootstrap 5** templates with interactive **RESTful JSON endpoints** and AJAX-driven client workflows. The system is organized into three domain-specific apps (`products`, `orders`, and `accounts`) sharing a unified responsive layout, custom stylesheets, and progressive JavaScript enhancements.

---

## Table of Contents

1. [Architecture & Module Overview](#architecture--module-overview)
2. [Project Directory Structure](#project-directory-structure)
3. [Tech Stack](#tech-stack)
4. [Quickstart & Local Setup](#quickstart--local-setup)
5. [Complete Endpoint Reference](#complete-endpoint-reference)
   - [Root & Admin](#root--admin)
   - [Products Module (`/products/`)](#products-module-products)
   - [Orders Module (`/orders/`)](#orders-module-orders)
   - [Accounts Module (`/accounts/`)](#accounts-module-accounts)
6. [Frontend Assets & Interactive Features](#frontend-assets--interactive-features)
7. [Verification & Endpoint Testing](#verification--endpoint-testing)
8. [Git Workflow](#git-workflow)

---

## Architecture & Module Overview

| Module | Responsibility | Key Capabilities |
| :--- | :--- | :--- |
| **`config`** | Core project settings & root routing | Redirects `/` to `/products/`, mounts `/admin/`, and includes app URL namespaces (`products`, `orders`, `accounts`). |
| **`products`** | Product catalog & inspection | Catalog browsing with live `?q=` filtering, search endpoint, category JSON feed, single-product HTML/JSON views, and `POST`-only note creation (`405` on `GET`). |
| **`orders`** | Order lifecycle & live JSON inspector | Order listing with status filters (`All`, `Confirmed`, `Pending`, `Delivered`, `Cancelled`), quick order creation (`POST`), detail page, single-order JSON, status cancellation (`POST`), and deletion (`POST`). |
| **`accounts`** | Authentication & session status | User registration, login with safe `next` redirect validation, `POST`/AJAX logout, protected profile view (`@login_required`), and live session status JSON. |

---

## Project Directory Structure

```text
shopeasy/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── .gitignore
├── README.md
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── products/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── migrations/
│       └── 0001_initial.py
├── orders/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── accounts/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── templates/
│   ├── base.html
│   ├── products/
│   │   ├── product_list.html
│   │   └── product_detail.html
│   ├── orders/
│   │   ├── order_list.html
│   │   └── order_detail.html
│   └── accounts/
│       ├── login.html
│       ├── register.html
│       └── profile.html
└── static/
    ├── css/
    │   ├── styles.css
    │   ├── products.css
    │   ├── orders.css
    │   └── accounts.css
    └── js/
        ├── app.js
        ├── orders.js
        └── accounts.js
```

---

## Tech Stack

* **Backend:** Python 3.x, Django (MVT architecture + `JsonResponse` APIs + CSRF protection)
* **Frontend:** HTML5 (Django Template Language with `base.html` inheritance blocks), Bootstrap 5.3, Custom CSS3 (`style.css`, `products.css`, `orders.css`, `accounts.css`), Vanilla ES6+ JavaScript (`fetch` API with `X-CSRFToken` & `X-Requested-With`)
* **Database:** SQLite3 (`db.sqlite3`) for authentication, sessions, and ORM models

---

## Quickstart & Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/saswata35/Shopeasy_Django_System.git
cd Shopeasy_Django_System/shopeasy
```

### 2. Create & Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies & Apply Migrations

```powershell
pip install -r requirements.txt
python manage.py migrate
```

### 4. Create an Admin Superuser (Optional)

```powershell
python manage.py createsuperuser
```

### 5. Run the Development Server

```powershell
python manage.py runserver
```

Visit **`http://127.0.0.1:8000/`** in your browser.

---

## Complete Endpoint Reference

Base URL: `http://127.0.0.1:8000`

### Root & Admin

| Method | Endpoint | URL Name | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | — | Redirects (`302 Found`) to `/products/`. |
| `GET` / `POST` | `/admin/` | — | Django administration dashboard. |

### Products Module (`/products/`)

| Method | Endpoint | URL Name | Query / Payload | Behavior & Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/products/` | `products:product_list` | Optional `?q=<term>` | `200 OK` — Renders product catalog grid filtered by name or category. |
| `GET` | `/products/search/` | `products:product_search` | Optional `?q=<term>` | `200 OK` — Plain-text search confirmation response. |
| `GET` | `/products/categories/` | `products:product_categories` | None | `200 OK` — Returns sorted list of product categories as JSON. |
| `POST` | `/products/create-note/` | `products:create_product_note` | `note`, `csrfmiddlewaretoken` | `201 Created` — Accepts product note via `POST` (`405 Method Not Allowed` on `GET`). |
| `GET` | `/products/<int:pk>/` | `products:product_detail` | Path `pk` (e.g., `1`) | `200 OK` — Renders single product detail page (`404` if missing). |
| `GET` | `/products/<int:pk>/json/` | `products:product_json` | Path `pk` (e.g., `1`) | `200 OK` — Returns single product object as JSON (`404` if missing). |

### Orders Module (`/orders/`)

| Method | Endpoint | URL Name | Query / Payload | Behavior & Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/orders/` | `orders:order_list` | Optional `?status=All\|Confirmed\|Pending\|Delivered\|Cancelled` | `200 OK` — Renders order management table, status filter pills, quick-create form, and live JSON inspector. |
| `POST` | `/orders/create/` | `orders:create_order` | `customer`, `item`, `quantity`, `price`, `csrfmiddlewaretoken` | `201 Created` — Appends a new order and returns JSON (`405` on `GET`). |
| `GET` | `/orders/<int:pk>/` | `orders:order_detail` | Path `pk` (e.g., `101`) | `200 OK` — Renders individual order detail page (`404` if missing). |
| `GET` | `/orders/<int:pk>/json/` | `orders:order_json` | Path `pk` (e.g., `101`) | `200 OK` — Returns single order payload as JSON (`404` if missing). |
| `POST` | `/orders/<int:pk>/cancel/` | `orders:cancel_order` | Path `pk`, `csrfmiddlewaretoken` | `200 OK` — Updates order status to `Cancelled` and returns JSON (`405` on `GET`). |
| `POST` | `/orders/<int:pk>/delete/` | `orders:delete_order` | Path `pk`, `csrfmiddlewaretoken` | `200 OK` — Deletes order and returns JSON confirmation (`405` on `GET`). |

### Accounts Module (`/accounts/`)

| Method | Endpoint | URL Name | Query / Payload | Behavior & Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `GET` / `POST` | `/accounts/register/` | `accounts:register` | `username`, `email`, `password`, `csrfmiddlewaretoken` | Renders registration form (`GET`); creates user, starts session, and redirects to `/accounts/profile/` (`POST`). |
| `GET` / `POST` | `/accounts/login/` | `accounts:login` | Optional `?next=`, `username`, `password`, `csrfmiddlewaretoken` | Renders sign-in form (`GET`); authenticates user and redirects safely (`POST`). |
| `POST` | `/accounts/logout/` | `accounts:logout` | `csrfmiddlewaretoken` | Terminates session; returns JSON for `XMLHttpRequest` or redirects to `/accounts/login/` (`405` on `GET`). |
| `GET` | `/accounts/profile/` | `accounts:profile` | Authenticated session | `200 OK` — Renders user profile, session status inspector, and logout actions (`302` to login if anonymous). |
| `GET` | `/accounts/status/json/` | `accounts:status_json` | Optional session cookie | `200 OK` — Returns `{"ok": true, "authenticated": bool, "user": {...} | null}`. |

---

## Frontend Assets & Interactive Features

* **`templates/base.html`**: Provides the responsive navigation bar and exposes `{% block extra_css %}` and `{% block extra_js %}` so each module loads only its required styles and scripts.
* **`static/css/`**:
  * `styles.css` — Global design tokens (`--se-*` CSS variables), navbar styling, cards, buttons, and focus states.
  * `products.css` — Catalog hero banner, hover-elevated product cards, category chips, stock badges, and JSON output terminal.
  * `orders.css` — Quick-create card, filter pills, table headers, status dot pills, and live JSON inspector panel.
  * `accounts.css` — Auth form cards, dark gradient profile banner, user metadata rows, and session JSON box.
* **`static/js/`**:
  * `orders.js` — Handles asynchronous order creation (`#create-order-form`), JSON inspection (`.js-order-json`), in-place status cancellation (`.js-cancel-order`), and DOM row deletion (`.js-delete-order`) with automatic CSRF token attachment.
  * `accounts.js` — Queries `/accounts/status/json/` and tests AJAX `POST` logout directly from the profile page.

---

## Verification & Endpoint Testing

With `python manage.py runserver` running, verify `GET` endpoints and `405 Method Not Allowed` protections via PowerShell:

```powershell
# Inspect JSON & search endpoints
curl.exe -i http://127.0.0.1:8000/products/categories/
curl.exe -i "http://127.0.0.1:8000/products/search/?q=pen"
curl.exe -i http://127.0.0.1:8000/orders/101/json/
curl.exe -i http://127.0.0.1:8000/accounts/status/json/

# Verify POST-only routes reject GET with 405 Method Not Allowed
curl.exe -i http://127.0.0.1:8000/products/create-note/
curl.exe -i http://127.0.0.1:8000/orders/create/
curl.exe -i http://127.0.0.1:8000/orders/101/cancel/
curl.exe -i http://127.0.0.1:8000/orders/101/delete/
curl.exe -i http://127.0.0.1:8000/accounts/logout/
```

---

## Git Workflow

To commit and push updates from the `shopeasy` project directory:

```powershell
git add .
git commit -m "Update ShopEasy modules, styles, and README"
git push -u origin main
```
