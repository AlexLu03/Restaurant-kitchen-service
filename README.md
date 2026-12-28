# Restaurant Kitchen Service

A Django web application for managing a restaurant kitchen menu and its cooks.

## Live demo

[Open the deployed project](https://restaurant-kitchen-service-i576.onrender.com/)

## Demo user 
login: demo
password: Test

## Features

- Manage cooks, dishes, and dish types.
- Assign cooks to dishes.
- Search cooks by username and years of experience.
- View dashboard statistics for cooks, dishes, and dish types.
- Protect dish types from deletion while dishes use them.
- Validate dish prices.

## Tech stack

- Python
- Django
- SQLite
- Django templates and Bootstrap
- `python-dotenv` for local environment settings


## Getting started

### 1. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install project dependencies

```powershell
pip install -r requirements-dev.txt
```

### 3. Configure the project

Copy `.env.example` to `.env`, generate a new Django secret key,
and fill in the local values in `.env`.

### 4. Set up the database

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run the server

```powershell
python manage.py runserver
```

### 6. Run tests

```powershell
python manage.py test
```

### Home page

![Home page](project_imgs/index_page.png)

### Cooks list page

![Cooks list page](project_imgs/cooks_list_page.png)

### Dish list page

![Dish list page](project_imgs/dish_list_page.png)

### Database model

![Database model](project_imgs/data_model.png)
