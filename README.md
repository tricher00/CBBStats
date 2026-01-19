# CBBStats

A Django-based web application for analyzing College Basketball statistics. This project scrapes data, stores it in a SQLite database, and presents it via a web interface.

## Project Structure

*   **CBBStats/**: Main Django project settings.
*   **Site/**: The Django application containing models, views, and templates.
*   **scripts/**: Custom Python scripts for data scraping (`ParseBoxscore.py`), scheduling (`GetSchedule.py`), and database operations (`SQLFunctions.py`).
*   **database/**: Stores the SQLite database (e.g., `cbb_18_19.db`).
*   **templates/**: HTML templates for the web interface.

## Prerequisites

*   Python 3.x (Note: Code contains some Python 2 legacy patterns like `raw_input` that may need updating).
*   Conda (recommended)

## Setup

1.  **Create Virtual Environment:**
    ```bash
    python -m venv CBB
    .\CBB\Scripts\activate
    pip install -r requirements.txt
    ```

2.  **Database Configuration:**
    The project expects a SQLite database at `database/cbb_18_19.db`.
    If you are following the project structure from college, copy the `.db` file from your scraper repo:
    ```powershell
    mkdir database
    copy ..\ncaa_cbb_scraper\cbb_18_19.db .\database\
    ```

3.  **Run the Server:**
    ```bash
    python manage.py runserver
    ```

4.  **Access the Application:**
    Navigate to `http://127.0.0.1:8000/` in your browser.

## Data Pipeline

The data is primarily managed via a separate scraper repository (found at `../ncaa_cbb_scraper`) which feeds the SQLite database. This repo contains the presentation layer and some utility scripts:
*   **Data Ingestion:** `ParseBoxscore.py` currently handles parsing.
*   **Database Interaction:** `SQLFunctions.py` handles direct raw SQL insertion and querying.
*   **Django Models:** The models in `Site/models.py` are set to `managed = False`, meaning they map to existing tables but do not handle schema migrations.

## Key Technologies

*   **Backend:** Django
*   **Database:** SQLite
*   **Data Processing:** Pandas, BeautifulSoup4
