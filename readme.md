
Todo API

A RESTful Todo API built with FastAPI, PostgreSQL and SQLAlchemy.

This project provides a backend API for managing users and their tasks, featuring JWT authentication, role-based access control (RBAC), database migrations, structured error handling and automated tests.

The main objective of this project is to build a maintainable, secure and scalable backend while applying modern Python backend development practices.

Features

Authentication

* User authentication using JWT.
* Access and refresh tokens.
* Secure password hashing using Argon2 through Pwdlib.
* Protected endpoints using authentication dependencies.

User Management

* User creation and management.
* Role-based access control.
* Administrative permissions.
* Administrators can delete users.
* Deleting a user automatically deletes all their associated todos through database cascading.

Todo Management

* Create todos.
* Retrieve todos.
* Update todos.
* Delete todos.
* User-specific access control to prevent unauthorized access to other users’ resources.

Authorization and Permissions

* Role-Based Access Control (RBAC).
* Centralized permission definitions.
* Reusable permission dependencies.
* Support for requiring one or multiple permissions.
* Separation between authentication and authorization.

Error Handling and Logging

* Centralized exception handlers.
* Consistent error responses returned to clients.
* Structured application logging.
* Middleware for request processing and execution-time monitoring.

Tech Stack

Technology	Purpose
Python	Programming language
FastAPI	API framework
PostgreSQL	Relational database
SQLAlchemy	ORM and database interactions
Alembic	Database migrations
Pwdlib	Password hashing with Argon2
JWT	Authentication and token management
Pytest	Automated testing
Git	Version control

Architecture and Design

The application is organized into separate modules to improve maintainability, readability and future extensibility.

Responsibilities are separated between database configuration, models, authentication, permissions, services, API routes and application configuration.

The architecture aims to keep business logic independent from HTTP concerns whenever possible.

Database Management

* PostgreSQL is used as the primary database.
* SQLAlchemy handles database interactions.
* Alembic manages database schema migrations.
* Foreign key constraints enforce data integrity.
* Cascading deletion ensures that deleting a user also removes their associated todos.

Query Optimization

Database queries are designed with performance and memory efficiency in mind.

Particular attention is given to:

* Avoiding N+1 query problems.
* Loading only the data required by each operation.
* Avoiding unnecessary loading of large collections into memory.
* Using appropriate SQLAlchemy loading strategies.

Security

Security is handled through multiple layers:

* Passwords are never stored in plain text.
* Password hashing is performed using Argon2.
* JWT tokens are used to authenticate requests.
* Permissions are checked independently from authentication.
* Resource ownership and authorization are enforced at the appropriate level.

Testing

Pytest is used to validate application behavior.

The test suite focuses primarily on API endpoint behavior, particularly Todo operations.

Tests are designed to verify:

* Successful requests.
* Authentication requirements.
* Permission restrictions.
* Resource ownership.
* Expected error responses.
* Data integrity.

A separate test database is used to isolate tests from the main application database.

Development Workflow

Git is used for version control and feature development.

Development takes place on dedicated branches rather than directly on main.

The main branch is intended to remain stable and contain only validated changes.

Tests are executed before integrating changes into the main branch.

Installation and Setup

Requirements

* Python
* PostgreSQL
* Git

Clone the repository

git clone <repository-url>
cd <project-directory>

Create a virtual environment

python -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies

Use the project’s dependency manager and installation instructions.

Environment variables

Create a .env file based on the provided .env.example.

Configure the required database connections, JWT settings and other application settings.

Run database migrations

alembic upgrade head

Start the development server

uvicorn app.main:app --reload

The API documentation is available through FastAPI’s Swagger UI at:

http://127.0.0.1:8000/docs

Run tests

python -m pytest

Make sure the test database is correctly configured before running the test suite.

Project Status

This project is an ongoing backend development project.

It serves as a practical foundation for exploring backend architecture, authentication, authorization, database management, asynchronous programming and automated testing with Python.