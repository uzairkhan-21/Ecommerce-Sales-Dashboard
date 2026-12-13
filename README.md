# E-commerce Sales Analysis Dashboard

A Streamlit dashboard built with Python using the supplied E-commerce Sales Excel workbook.

## Project contents
- `app.py` — interactive Streamlit dashboard
- `clean_data.py` — reproducible data-cleaning script
- `data/raw/` — preserved original Excel workbook
- `data/processed/` — cleaned CSV/Excel files and cleaning report
- `requirements.txt` — Python dependencies

## Run locally
1. Open this folder in VS Code.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (optional but recommended):

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

## Rebuild cleaned data
```bash
python clean_data.py
```

## Deployment
Push the complete project folder to a GitHub repository. In Streamlit Community Cloud, create a new app, select the repository, branch, and `app.py` as the main file.

## Cleaning notes
The original workbook is preserved. The `Data` worksheet is used for analysis; text whitespace is trimmed and date/numeric columns are converted. Exact duplicates are removed if present. Missing values and negative profits are not silently fabricated or discarded. Review `data/processed/cleaning_report.json` for the source-specific checks.
