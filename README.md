# Inventory Management System

## Project Overview
The Inventory Management System is a Python-based web application designed to manage products and stock efficiently.

The system allows users to add, view, update, and delete products while storing data in an SQLite database.

## Features
- Add new products.
- View all available products.
- Update product prices and quantities.
- Delete products.
- Search for products.
- Validate product prices and quantities.
- Store product data using SQLite.
- Automated testing using Pytest.
- Code coverage measurement using Pytest-Cov.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- Pytest
- Pytest-Cov
- Git and GitHub

## Project Structure

```text
inventory/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── inventory.py
│   ├── main.py
│   └── product.py
│
├── templates/
│   └── index.html
│
├── tests/
│   ├── __init__.py
│   ├── test_inventory.py
│   └── test_main.py
│
├── inventory.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd inventory
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m app.main
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Run Tests

To execute all automated tests:

```bash
python -m pytest -v
```

To generate a code coverage report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

## Testing

The project uses Pytest for automated testing.

Tests cover:
- Product creation.
- Product deletion.
- Product updates.
- Invalid product data.
- Database operations.
- Flask application routes.

## Author

Developed as a Software Engineering course project.