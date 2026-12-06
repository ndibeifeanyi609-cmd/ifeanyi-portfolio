# Python QA Test Report

## Project and purpose

This report documents the Python testing practice suite in this portfolio. It demonstrates repeatable testing of API-client behaviour, database operations, file utilities and data validation using pytest.

**Environment configured in CI**
- Ubuntu GitHub Actions runner
- Python 3.12
- Node.js 20 for the repository's existing JavaScript checks
- pytest, requests, requests-mock, pytest-html and pytest-cov

## Scope and test areas

| Area | What is exercised | Test approach |
|---|---|---|
| API client | Successful and unsuccessful HTTP responses, status codes, JSON response handling, invalid fields, malformed responses, timeouts and request exceptions | pytest with mocked HTTP responses; no live service is called |
| Database | SQLite initialization, CRUD operations, record isolation, constraints, parameterized queries and transaction rollback | Fresh in-memory SQLite database and synthetic records |
| File handling | File utility return paths, explicit text encoding, JSON value types and empty JSON files | pytest using controlled test files |
| Data validation | Input and data-shape validation | pytest with representative valid and invalid values |
| CSV data processing | Required columns, category grouping, decimal totals, whitespace, empty files and invalid numeric values | pytest with synthetic CSV files in temporary directories |
| Python unit tests | Calculator behaviour | pytest unit tests |

## Test design and quality practices

- Reusable pytest fixtures are used to prepare repeatable test conditions.
- Parameterized cases exercise multiple inputs and edge conditions.
- Mocked HTTP responses keep API tests deterministic and independent of network availability.
- Database tests use a fresh in-memory SQLite database and synthetic records.
- Tests cover both expected behaviour and failure paths.
- The CI workflow runs the Python suites automatically on pull requests to, and pushes to, the `main` branch.

## Running the tests locally

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the Python suites:

```bash
python -m pytest -v python-tests python-api-testing python-db-testing python-file-testing python-data-processing
```

Generate a combined coverage report:

```bash
python -m pytest -v python-tests python-api-testing python-db-testing python-file-testing --cov=api_client --cov=db_client --cov=file_utils --cov=data_validation --cov=csv_report --cov-report=term-missing --cov-report=html:python-coverage-html
```

Run the repository's full CI-equivalent checks:

```bash
npm test
python -m pytest -v python-tests
python -m pytest -v python-api-testing --html=python-api-testing-report.html --self-contained-html
python -m pytest -v python-file-testing --html=python-file-testing-report.html --self-contained-html
python -m pytest -v python-db-testing --html=python-db-testing-report.html --self-contained-html
python -m pytest -v python-data-processing --html=python-csv-testing-report.html --self-contained-html --html=python-csv-testing-report.html --self-contained-html
```

## CI evidence and report artifacts

The GitHub Actions workflow is defined in `.github/workflows/ci.yml`. It:
1. Runs the JavaScript checks with Node.js 20.
2. Installs the Python development dependencies and runs the Python 3.12 suites.
3. Runs CSV data-processing tests using synthetic datasets, alongside the API, file-handling and database suites.
4. Generates a dedicated HTML report for CSV tests and a combined HTML coverage report for the named Python modules.
5. Uploads the HTML reports and coverage directory as workflow artifacts, including on failure where configured.

**Recorded CI validation:** The GitHub Actions check named **Node.js 20 and Python 3.12 checks** completed successfully for the Python QA edge-case update on 6 December 2026. The check completed in 28 seconds. This is a recorded workflow result, not a claim that every future run will pass.

Open the repository's **Actions** tab, select the relevant **Portfolio CI** run, and download the artifacts:
- `python-api-testing-report`
- `python-file-testing-report`
- `python-database-testing-report`
- `python-csv-testing-report`
- `python-coverage-html-report`

Test counts and coverage percentages are intentionally not hard-coded here; they should be taken from the generated report for the specific CI run.

## Scope boundaries

- The API suite uses mocked responses and synthetic data. It does not call a live API or access ChatTBM.
- The database suite uses in-memory SQLite. It does not connect to ChatTBM, staging, production or an external PostgreSQL database.
- These are portfolio practice and demonstration suites. They show hands-on testing techniques; they are not evidence of production-scale performance testing, security certification or formal QA employment.

## Skills demonstrated

Python testing · pytest · reusable fixtures · parameterized tests · API-client testing · HTTP response validation · exception handling · SQLite CRUD testing · data validation · CSV data processing · decimal arithmetic · file and JSON testing · test automation · GitHub Actions CI · HTML test reports · coverage reporting
