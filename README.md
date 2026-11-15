# Ecommer Django

A full-featured e-commerce web application built with **Django**. Customers can browse products, add them to a cart and place orders, while administrators manage the catalog and orders from the Django admin panel.

> TODO: Add a one-line description of what makes your store different (for example, the product category it sells).

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Screenshots](#screenshots)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Running Tests](#running-tests)
- [Contributing](#contributing)
- [Author](#author)

---

## Features

> TODO: Keep only what your project really does and delete the rest.

- User registration, login and logout
- Product listing with categories
- Product detail pages
- Search and filtering
- Shopping cart (add, update, remove items)
- Checkout and order placement
- Order history for logged-in users
- Admin dashboard to manage products, categories, users and orders
- Responsive design

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript (TODO: add Bootstrap / Tailwind if used) |
| Database | SQLite (default) — TODO: change if you use PostgreSQL or MySQL |
| Payments | TODO: Razorpay / Stripe / Cash on delivery, or remove this row |

---

## Screenshots

> TODO: Add screenshots to a `screenshots/` folder and link them here.

```md
![Home page](screenshots/home.png)
![Product page](screenshots/product.png)
![Cart](screenshots/cart.png)
```

---

## Getting Started

### Prerequisites

- Python 3.9 or newer
- pip
- Git

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/krish-1114/Ecommer_Django.git
   cd Ecommer_Django
   ```

2. **Create and activate a virtual environment**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   > TODO: If there is no `requirements.txt` yet, create one with `pip freeze > requirements.txt`.

4. **Set up environment variables** (see [Environment Variables](#environment-variables))

5. **Apply database migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create an admin user**

   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   Open <http://127.0.0.1:8000/> in your browser.

---

## Environment Variables

Create a `.env` file in the project root (next to `manage.py`). Never commit this file.

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# TODO: add only the keys your project uses, for example:
# EMAIL_HOST_USER=your-email@example.com
# EMAIL_HOST_PASSWORD=your-email-password
# RAZORPAY_KEY_ID=your-key-id
# RAZORPAY_KEY_SECRET=your-key-secret
```

---

## Project Structure

> TODO: Replace this with your real folder layout (run `tree /F` on Windows or `tree` on macOS/Linux).

```text
Ecommer_Django/
├── manage.py
├── requirements.txt
├── README.md
├── <project_name>/        # settings, urls, wsgi/asgi
├── <store_app>/           # models, views, urls, templates
├── templates/
├── static/
└── media/                 # uploaded product images
```

---

## Usage

**As a customer**

1. Register or log in.
2. Browse or search for products.
3. Add items to the cart.
4. Check out and place an order.

**As an admin**

1. Go to <http://127.0.0.1:8000/admin/> and log in with your superuser account.
2. Add categories and products (with images and prices).
3. View and update customer orders.

---

## Running Tests

```bash
python manage.py test
```

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a pull request

---

## Author

**Krish** — [@krish-1114](https://github.com/krish-1114)

---

## License

> TODO: Add a license (for example MIT) or delete this section.
