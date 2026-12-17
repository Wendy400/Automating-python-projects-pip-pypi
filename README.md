# Automating Python Projects with pip, PyPI & Scripting

## Project Description

This project demonstrates Python scripting, package management, API integration, and file handling.

It uses the `requests` package to retrieve data from a public API and saves the results into a text file. It also includes a log generation function that writes user activities to a dated text file.

## Project Structure

```text
.
├── lib/
│   ├── __init__.py
│   ├── generate_log.py
│   └── fetch_data.py
├── testing/
├── requirements.txt
├── fetched_data.txt
└── README.md
```

## Technologies Used

- Python
- pip and PyPI
- Requests
- Pytest
- JSONPlaceholder API

## Setup and Installation

1. Clone the repository:

```bash
git clone <your-forked-repository-url>
cd Automating-python-projects-pip-pypi
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Scripts

**Generate a log file:**

```bash
python -m lib.generate_log
```

**Fetch data from the API and save it:**

```bash
python -m lib.fetch_data
```

The fetched information is saved in `fetched_data.txt`.

## Running Tests

Run the automated tests using:

```bash
pytest
```
If pytest is not installed run:

```bash 
sudo apt install python3-pytest
```

## Learning Objectives

- Installing and managing Python packages using pip.
- Importing and using external libraries.
- Fetching data from a public API using requests.
- Writing data to text files using Python File I/O.
- Creating reusable Python functions.
- Using `if __name__ == "__main__":` for modular execution.
- Testing Python functions using pytest.

## Author

Wendy Wahome
