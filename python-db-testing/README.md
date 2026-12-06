# Python Database Testing Practice

An isolated learning project for testing database access with Python, SQLite and pytest.

## Scope

The suite uses a fresh in-memory SQLite database for each test and synthetic records only. It does not connect to ChatTBM, staging, production or any external database.

## Skills practised

- SQL SELECT, INSERT, UPDATE and DELETE operations
- CRUD verification and record-count assertions
- Database constraints, including UNIQUE and CHECK
- Parameterized SQL queries and basic SQL-injection resistance checks
- Transaction rollback after an exception
- Reusable pytest fixtures and parameterized test cases
- Isolated test data and repeatable test execution

## Run locally

Install the repository's development dependencies, then run:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v python-db-testing
```

The repository CI workflow runs this suite with Python 3.12 alongside the JavaScript, Python unit and Python API tests.

## Evidence and limitations

This is a practice suite using SQLite in memory. It demonstrates foundational SQL and database-testing techniques; it is not evidence of production database administration or testing against PostgreSQL.
