# Task Manager API

A simple FastAPI-based task management backend with user authentication via JWT tokens. This project demonstrates route protection, logging, database interaction with SQLAlchemy, and basic CRUD operations.

## Features

- User registration and login
- JWT token generation and validation
- Protected task routes (CRUD) requiring auth header
- SQLAlchemy ORM models for users and tasks
- Logging using a custom `Logger` utility

## Project Structure

```
main.py
requirements.txt
app/
├── config
│   └── database.py
├── dependencies
│   └── auth_dependency.py
├── models
│   ├── task_model.py
│   └── user_model.py
├── routes
│   ├── auth_routes.py
│   └── task_routes.py
├── schemas
│   ├── task_schema.py
│   └── user_schema.py
├── services
│   ├── auth_service.py
│   └── task_service.py
└── utils
    ├── jwt_handler.py
    ├── logger.py
    └── password_handler.py
```

## Setup

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Set environment variables (e.g. in a `.env` file):
   ```ini
   HOST=localhost
   USERNAME=root
   PASSWORD=
   DATABASE_NAME=task_manager
   ```
3. Run database migrations / create tables (handle externally or via SQLAlchemy).
4. Start the server:
   ```bash
   uvicorn main:app --reload
   ```

## Usage

Refer to earlier message for curl examples on registering, logging in, and calling task endpoints with the `Authorization` header.

## Logging

Logs are written to `./logs/app.log` by default. Ensure the `logs` directory exists or create it.

## License

MIT License
