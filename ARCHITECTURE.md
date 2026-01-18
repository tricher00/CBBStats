
# Architecture Overview

## System Context
CBBStats is a monolithic web application designed to track and display college basketball statistics. It combines a data scraping pipeline with a Django web frontend.

## Components

### 1. Data Layer (SQLite)
*   **Storage:** Data is stored in a SQLite database (`cbb_18_19.db`).
*   **Schema:** Tables include `conference`, `game`, `game_line`, `player`, and `team`.
*   **Management:**
    *   **Django ORM:** Used primarily for *reading* data in Views (`Site/models.py` has `managed = False`).
    *   **Raw SQL:** Used for *writing* data and complex aggregation queries (`scripts/SQLFunctions.py`).

### 2. Application Logic (Django `Site` App)
*   **Views:** Retrieve data using both Django ORM models and helper functions from `SQLFunctions.py`.
*   **Models:** `models.py` defines the schema but delegates management (creation/updates) to external scripts.
*   **Templates:** Standard Django templates render the UI.

### 3. Data Processing (`scripts/`)
*   **Scripts:** Standalone Python scripts designed to be run (possibly via cron or manually) to update the database.
*   **`SQLFunctions.py`:** A utility library serving as a data access layer for the scripts, executing raw SQL queries for performance or complexity reasons not handled by the ORM at the time of writing.

## Design Patterns & Observations

*   **Hybrid Data Access:** The application uses a mix of ORM and raw SQL. The Raw SQL layer manually constructs objects or returns Pandas DataFrames.
*   **Legacy Compatibility:** Presence of `raw_input` suggests Python 2 compatibilty or older code origins.
*   **Manual Dependency Injection:** The scripts import each other directly. `SQLFunctions` acts as a global data helper.

## Design Decisions & History

*   **Split-Brain Architecture**: The separation between data ingestion (scraper) and presentation (this web app) is a result of data accessibility challenges. A separate scraper tool (located in `../ncaa_cbb_scraper`) was built to handle the complex task of gathering statistics, dumping them into SQLite.
*   **Database Choice**: SQLite was chosen for ease of local development and portability (single file database).
*   **Security Model**: As a local-only academic/hobby project, strict security controls (like preventing SQL injection in the admin scripts) were deprioritized in favor of development speed.

## Data Flow
1.  **Scraping (External):** Data is collected by the separate `ncaa_cbb_scraper` repo.
2.  **Processing:** Data is parsed and cleaned.
3.  **Storage:** `SQLFunctions.py` inserts data into SQLite via `INSERT` statements.
4.  **Presentation:** Django Views query the DB (via ORM or SQL helper) -> Pass Context -> Render Template.
