# 🛍️ ShopAlpha — E-Commerce Store
### CodeAlpha Internship Task 1

A full-featured e-commerce web application built with **Django (Python)** backend and **HTML/CSS/JavaScript** frontend.

---

## ✅ Features Implemented

| Feature | Status |
|---|---|
| Product Listings (with search & filter by category) | ✅ |
| Product Detail Page | ✅ |
| Shopping Cart (session-based, persistent) | ✅ |
| User Registration & Login | ✅ |
| Order Processing & Checkout | ✅ |
| Order History & Detail View | ✅ |
| User Profile Management | ✅ |
| Django Admin Panel | ✅ |
| Database (SQLite) for Products, Users, Orders | ✅ |
| Stock Management (auto-deduct on order) | ✅ |
| Category Filtering | ✅ |
| Responsive Dark UI | ✅ |

---

## 🏗️ Project Structure

```
ecommerce/
├── manage.py              # Django management script
├── settings.py            # Project settings
├── urls.py                # Root URL routing
├── seed_data.py           # Sample data loader
├── requirements.txt       # Python dependencies
├── db.sqlite3             # SQLite database (auto-created)
├── media/                 # User uploaded images
└── store/                 # Main app
    ├── models.py          # Database models
    ├── views.py           # Business logic / request handlers
    ├── urls.py            # App URL routing
    ├── forms.py           # Django forms
    ├── admin.py           # Admin panel config
    ├── context_processors.py  # Cart count injector
    └── templates/store/
        ├── base.html         # Base layout + navbar
        ├── home.html         # Product listing
        ├── product_detail.html
        ├── cart.html
        ├── checkout.html
        ├── order_detail.html
        ├── my_orders.html
        ├── login.html
        ├── register.html
        └── profile.html
```

---

## ⚙️ Database Models

### Product
- name, slug, description, price, stock, image
- Linked to Category
- `is_active` flag, `is_in_stock` property

### Order
- Linked to User
- Status: pending → confirmed → shipped → delivered → cancelled
- Stores shipping address and total price

### OrderItem
- Links Order ↔ Product
- Stores quantity and price at time of purchase (price history)

### UserProfile
- One-to-one with Django's built-in User
- Stores phone and default address

---

## 🚀 Setup Instructions

### Step 1 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Apply Migrations
```bash
python manage.py makemigrations store
python manage.py migrate
```

### Step 3 — Load Sample Data
```bash
python seed_data.py
```
This creates:
- 5 categories (Electronics, Clothing, Books, Home & Garden, Sports)
- 14 sample products with realistic descriptions and prices
- Admin user: `admin` / `admin123`
- Demo user: `demo` / `demo123`

### Step 4 — Run the Server
```bash
python manage.py runserver
```

### Step 5 — Open in Browser
- 🌐 **Store:** http://127.0.0.1:8000
- 🔧 **Admin Panel:** http://127.0.0.1:8000/admin

---

## 🧭 URL Map

| URL | Page |
|---|---|
| `/` | Home / Product Listing |
| `/product/<slug>/` | Product Detail |
| `/cart/` | Shopping Cart |
| `/checkout/` | Checkout |
| `/orders/` | My Orders |
| `/orders/<id>/` | Order Detail |
| `/register/` | Register |
| `/login/` | Login |
| `/logout/` | Logout |
| `/profile/` | User Profile |
| `/admin/` | Admin Panel |

---

## 🛒 How It Works

1. **Browse** products on the home page, filter by category or search
2. **Click** a product to view its details
3. **Add to Cart** — stored in Django session (no login required)
4. **Register/Login** when proceeding to checkout
5. **Checkout** — enter shipping address, choose payment method
6. **Order placed** — stock is deducted, order record created
7. **Track orders** in "My Orders" section

---

## 🛠️ Tech Stack

- **Backend:** Django 4.2, Python 3.x
- **Database:** SQLite (easy switch to PostgreSQL for production)
- **Frontend:** HTML5, CSS3 (CSS Variables, Grid, Flexbox), Vanilla JS
- **Auth:** Django's built-in authentication system
- **Admin:** Django Admin (fully configured)

---

*Built for CodeAlpha Internship — Task 1: Simple E-commerce Store*
