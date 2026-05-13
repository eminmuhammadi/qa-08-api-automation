# Petstore API testing using Playwright

## Create virtual environment

```sh
$ py -m venv .venv
```

## Activate virtual environment

```sh
$ source .venv/Scripts/Activate
```

## Install Dependencies

### Install dependencies manually

```sh
$ py -m pip install pytest pytest-playwright pytest-html pytest-tagging
```

### Install dependencies automatically

#### Export all dependencies into requirements.txt file

```sh
py -m pip freeze > requirements.txt
```

#### Import all dependencies from requirements.txt file

```sh
py -m pip install -r requirements.txt
```

## Run the tests

```sh
py -m pytest tests/. -v --tags login --html=reports/report.html
```