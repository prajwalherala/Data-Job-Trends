#  Data Job Trend Analysis

## Project Overview

This mini project explores monthly posting trends, fresher openings, and skill requirements across three roles: **Data Analyst**, **Data Scientist**, and **ML Engineer**. The dataset is stored in MySQL, analyzed in a Python notebook, and presented in an interactive Streamlit dashboard.

## Dataset

The dataset contains **18 synthetic  job postings** from August to October 2026. Each record includes a job ID, role, posting date, minimum experience, and required skills. A posting is counted as fresher-friendly when its minimum experience requirement is zero years.

## Tools Used

| Tool | Purpose |
| --- | --- |
| MySQL | Store and retrieve job postings |
| Python and Pandas | Perform exploratory data analysis |
| Matplotlib | Create notebook charts |
| Streamlit | Build the interactive dashboard |
| VS Code | Develop and run the project |

## Project Files

| File | Purpose |
| --- | --- |
| `job_data.sql` | Creates the database and loads the sample postings |
| Jupyter notebook (`.ipynb`) | Retrieves the data, checks for missing values, summarizes the results, and plots the findings |
| `app.py` | Runs the Streamlit dashboard |
| `README.md` | Explains the project and how to run it |


## How to Run

1. Run `job_data.sql` in MySQL Workbench to create and populate the `job_trends` database.

2. Open the project folder in VS Code and install the dependencies.

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Start the dashboard.

   ```powershell
   python -m streamlit run app.py
   ```

4. Open the local URL shown in the terminal and enter your MySQL password in the sidebar. The app uses `localhost` and the `root` username by default. Update the connection settings in `app.py` if yours differ.

## Dashboard Features

- Compare monthly posting counts across the three roles.
- Filter by role or view only postings with a zero-year experience requirement.
- View fresher openings by role and the five most frequently listed skills.
- Explore individual postings in a filterable table.

## Key Findings

- **Monthly posting trend** — Postings rose from 4 in August to 6 in September and 8 in October.
- **Fresher openings** — Data Analyst accounted for 7 of the 10 fresher openings.
- **Most mentioned skill** — SQL appeared in 8 of the 10 fresher postings.

## Data Scope

The findings describe a synthetic dataset created for exploratory data analysis practice.