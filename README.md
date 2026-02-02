# Secret Santa Assignment System

A Python console application to automate Secret Santa assignments. It assigns a "Secret Child" to each employee while adhering to specific constraints to ensure a fun and fair exchange.

## Features

-   **Randomized Assignments:** Randomly assigns a "Secret Child" to each "Secret Santa".
-   **Constraints Handling:**
    -   An employee cannot be their own Secret Santa.
    -   An employee cannot be assigned the same child as the previous year (if previous data is provided).
    -   Each employee is assigned exactly one child.
    -   Each child is assigned exactly one Santa.
-   **CSV Support:** Reads employee data and previous year's data from CSV files.
-   **Validation:** Validates input CSV files for required columns.

## Prerequisites

-   Python 3.6 or higher installed on your system.

## Project Structure

```
secret-santa/
├── main.py                   # Entry point of the application
├── model/
│   ├── __init__.py
│   └── secret_santa.py       # Core logic for assignments
├── service/
│   ├── __init__.py
│   ├── csv_handler.py        # Handles reading and writing CSV files
│   └── validation_handler.py # Validates input data structure
├── Employee-List.csv         # Sample input file
└── README.md
```

## How to Run

1.  **Open a terminal** or command prompt.
2.  **Navigate** to the project directory:
    ```bash
    cd path/to/secret-santa
    ```
3.  **Run the application**:
    ```bash
    python main.py
    ```

## Usage Instructions

1.  **Employee Data**: When prompted, enter the **CSV filename** for the current list of employees (e.g., `Employee-List.csv`).
    *   Make sure the file is in the same directory or provide the full path.
2.  **Last Year's Data (Optional)**: Enter the **CSV filename** for last year's assignment results to prevent repeat assignments. 
    *   If this is the first year or you don't have the file, simply press **Enter** to skip.
3.  **Result**: The program will generate the assignments and save them to a new CSV file named `secret_santa_<TIMESTAMP>.csv` (e.g., `secret_santa_20231025_120000.csv`).

## Input File Formats

### 1. Employee List CSV
The input CSV file must contain the following headers:
-   `Employee_Name`
-   `Employee_EmailID`

**Example:**
```csv
Employee_Name,Employee_EmailID
John Doe,john@example.com
Jane Smith,jane@example.com
```

### 2. Last Year's Data CSV (Optional)
If provided, this file must contain the following headers:
-   `Employee_Name`
-   `Employee_EmailID`
-   `Secret_Child_Name`
-   `Secret_Child_EmailID`

## Output Format

The output CSV file will contain the generated pairings:
-   `Employee_Name`
-   `Employee_EmailID`
-   `Secret_Child_Name`
-   `Secret_Child_EmailID`
