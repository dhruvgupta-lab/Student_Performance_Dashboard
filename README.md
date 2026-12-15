# Student Performance and Attendance Dashboard

Beginner-friendly academic project using Python, Oracle SQL and Power BI.

## Important: replace the demo CSV
`Dataset/demo_student_performance.csv` is synthetic demonstration data included only so the code can run immediately.
It is NOT the real Kaggle dataset and must not be presented as collected research data.
Download your chosen Kaggle CSV and copy it into `Dataset/` as `student_performance.csv`.
Keep the real column names; the Python script normalizes spaces and case.

## Setup
1. Install Python 3.10+.
2. Open terminal in the `Python` folder.
3. Run: `pip install -r requirements.txt`
4. Run: `python analyze_students.py`
5. Find cleaned CSV, Excel, summary and charts in `Output/`.

## Oracle SQL
Run scripts in `Oracle_SQL/` using Oracle SQL Developer. Import the cleaned CSV into the table.
The SQL schema is a starter template; adjust it to match the columns in your actual cleaned CSV.

## Power BI
Follow `PowerBI/dashboard_guide.md` and import `Output/cleaned_student_performance.csv`.

## Project integrity
- Verify all column names and calculations against the downloaded dataset.
- The included sample data is synthetic.
- This project analyzes performance and attendance; it does not establish dropout prediction without a dropout-status label.
- Do not publish student names, emails or other personal information.

## Run the Streamlit dashboard

1. Open this project folder in VS Code.
2. Open **Terminal > New Terminal**. Make sure the terminal is at the project root (the folder containing `app.py`).
3. Run:

   ```powershell
   .\run_streamlit.ps1
   ```

   If PowerShell blocks the script, run this command for this terminal session, then retry:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\run_streamlit.ps1
   ```

4. Streamlit will show a local URL, usually `http://localhost:8501`. Open it in your browser.
5. To stop the app, click the terminal and press **Ctrl+C**.

You can also run it without the PowerShell script:

```powershell
py -m pip install -r Python/requirements.txt
py -m streamlit run app.py
```

The Streamlit app uses the real CSV if you upload it in the sidebar or place it in `Dataset` as `student_performance.csv`. Otherwise it uses the included synthetic demo CSV. Do not report demo data as real research data.
