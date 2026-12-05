# MoviePicker

## Description
MoviePicker is a simple Python web application that helps users choose a random movie based on their preferred genre.

The user selects a genre, and the application displays a randomly selected movie along with its image.

## Technologies
- Python
- Flask
- HTML
- Pytest
- Ruff

## Project Structure
- `app.py` – Main Flask application and movie selection logic.
- `main.py` – Additional Python file.
- `templates/` – Contains the HTML page.
- `static/images/` – Contains the movie images.
- `test_app.py` – Unit tests.
- `.github/workflows/ci.yml` – GitHub Actions CI pipeline.
- `requirements.txt` – Required Python packages.

## Installation

Clone the repository:

```bash
git clone https://github.com/MaayaneMsika/MoviePicker.git
```

Navigate to the project directory:


cd MoviePicker
```

Install the required packages:


pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

## Run Unit Tests

```bash
pytest
```

## CI Pipeline

The project uses GitHub Actions.

The pipeline is triggered whenever code is pushed to the `main` branch.

It includes the following steps:
1. Restore dependencies.
2. Lint – check code quality using Ruff.
3. Unit Tests – run tests using Pytest.
