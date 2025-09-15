# Smart Inventory & Billing System

A **real-world Django project** for managing customers, products, sales, and reporting for small businesses.

---

## 🚀 Features

- **Authentication**
  - User login, logout, and registration
  - Role-based navigation (Dashboard, Customers, Products, Sales)
  - Django messages integrated with dismiss button

- **Customer Management**
  - Add, update, delete customers
  - Store customer details (name, email, phone)

- **Product Management**
  - Add, update, delete products
  - Track stock levels and categories
  - Low stock alerts

- **Sales & Billing**
  - Create invoices
  - Manage sales history
  - Automatic stock deduction when selling

- **Reports & Dashboard**
  - Overview of total customers, products, sales, invoices
  - Low stock alerts
  - Extendable with charts/analytics

---

## 📂 Project Structure

```
smart_inventory_billing/
│── customers/       # Manage customers
│── products/        # Manage products & stock
│── sales/           # Manage invoices & sales
│── dashboard/       # Business overview & analytics
│── templates/       # HTML templates (base.html included)
│── static/          # CSS, JS, and static files
│── manage.py        # Django entry point
```

---

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/zainchodry/smart-billing-django.git
   cd smart-billing-django
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate    # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Start the server:
   ```bash
   python manage.py runserver
   ```

---

## 🔑 Default URLs

- Dashboard: `/`
- Customers: `/customers/`
- Products: `/products/`
- Sales: `/sales/`
- Login: `/login/`
- Register: `/register/`
- Logout: `/logout/`

---

## 📸 Screenshots

(Add screenshots of dashboard, customer list, product list, sales, etc.)

---

## 🛠️ Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite (default, can be replaced with PostgreSQL/MySQL)
- **Frontend**: HTML, CSS, Django Templates
- **Authentication**: Django Auth System
- **Messaging**: Django Messages Framework

---

## 🧑‍💻 Author

Developed by **Your Name** ✨  
Feel free to contribute, raise issues, or fork this project.

---

## 📜 License

This project is licensed under the MIT License.