# Python Security and Code-Quality Checks

This portfolio uses automated static checks alongside its existing pytest suites.

## Tools

- **Bandit** scans Python source for common security issues. Findings require human review; a clean scan is not a security certification.
- **pip-audit** checks installed Python packages for known published vulnerabilities.
- **Ruff** checks Python code for common errors, style issues and import organisation.

## Local commands

Install the development tools:

```bash
python -m pip install -r requirements-dev.txt
```

Run the checks:

```bash
python -m bandit -c .bandit -r python-tests python-api-testing python-db-testing python-file-testing python-data-processing
python -m pip_audit -r requirements-dev.txt
python -m ruff check python-tests python-api-testing python-db-testing python-file-testing python-data-processing
```

## Scope and limitations

These checks cover the listed Python test suites and the pinned development requirements. They do not constitute penetration testing, dependency review of every runtime environment, or a guarantee that the portfolio application is secure. Findings must be triaged and documented before being described as resolved.
