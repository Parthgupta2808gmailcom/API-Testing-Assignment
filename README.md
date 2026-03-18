# Student Task API

## Overview
This project contains a REST API for managing student tasks and an automated test suite. It is built using [FastAPI](https://fastapi.tiangolo.com/) and tested with [pytest](https://docs.pytest.org/).

The API allows users to create tasks, retrieve a list of all tasks, retrieve individual tasks, and mark tasks as complete.

## Directory Structure
- `main.py`: The main FastAPI application containing the Student Task API endpoints.
- `test_main.py`: The pytest test suite testing the functionality of the API.
- `requirements.txt`: Python package dependencies.
- `run.sh`: A helper script to setup the virtual environment, install dependencies, run the tests, and start the development server.
- `test_output.txt`: The output from running the `pytest` test suite.
- `screenshots/`: Folder for saving relevant screenshots.

## Setup Instructions

### Quick Start
You can use the provided bash script to quickly run everything:
```bash
./run.sh
```

### Manual Setup
1. Create a virtual environment and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application locally:
   ```bash
   uvicorn main:app --reload
   ```
4. Open a browser and navigate to `http://127.0.0.1:8000/docs` to view the Swagger UI.

## Testing
To run the automated tests, simply execute:
```bash
pytest
```
Alternatively, to capture the output to a file:
```bash
pytest > test_output.txt
```
