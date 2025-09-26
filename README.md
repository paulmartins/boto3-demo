# Boto3 Demo

## Getting started

This project is using a python environment managed by [poetry](https://python-poetry.org/).  
You can find below some useful poetry commands to get started with poetry.

```bash
# Tell poetry to use python 3.13
$> poetry config virtualenvs.in-project true
$> poetry env use 3.13

# Locally install all dependencies
$> poetry install --with dev

# Install a dependency to be used in the production image
$> poetry add <my-package>

# Install a dependency to be used in development or testing (ie not required in prod)
$> poetry add <my-dev-package> --group dev

# Code formatting
$> poetry run black .
$> poetry run isort .
$> poetry run ruff check .

# Running unit tests
$> poetry run pytest -vs
# Run the unit tests + show the code coverage
$> poetry run coverage run -m pytest -vs && poetry run coverage report -m
```

Note that all of the modules run by poetry have settings that can be updated inside the `pyproject.toml` file.  
For example, if you want to update the coverage failure threshold, lookup the `tool.coverage.report` setting:

```toml
[tool.coverage.report]
fail_under = 98
```
