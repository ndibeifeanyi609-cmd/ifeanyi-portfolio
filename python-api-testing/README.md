# Python API Testing Practice

A learning project for practising API-client testing with Python, pytest and mocked HTTP responses.

## Scope

This project uses a small example client and mocked responses. It does not call a live service, use credentials, or access ChatTBM. The sample user data is synthetic.

## Skills practised

- Sending HTTP GET requests with `requests`
- Checking HTTP status codes and JSON response structure
- Testing successful and unsuccessful responses
- Handling invalid JSON and request failures
- Isolating tests from network availability with `requests-mock`
- Running repeatable tests with pytest

## Run locally

Use Python 3.12 or a compatible Python 3 version.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v python-api-testing
```

The repository's GitHub Actions workflow also runs these tests alongside the existing Node.js 20 and Python unit tests.

## Advanced test coverage

The suite practises reusable pytest fixtures, parameterized test data, HTTP status-code coverage, malformed response validation, timeout and connection-failure handling.

GitHub Actions generates a self-contained HTML report named `python-api-testing-report` and uploads it as a workflow artifact, including when tests fail.
