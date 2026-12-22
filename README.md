# Restaurant Kitchen Service

A Django web application for managing a restaurant kitchen menu and its cooks.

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

## How to start 

### 1. Create and active a virtual environment

'''powershell
py -m venv .venv
.venv/Scripts/activate