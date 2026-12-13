# Retail Sales Dashboard

An interactive business analytics dashboard built with Python to analyze retail sales data and generate useful business insights.

## Features

- CSV and Excel data upload
- Data cleaning and preprocessing
- Revenue and average order value calculation
- Monthly sales trend analysis
- Top 10 best-selling products by revenue
- Interactive charts and country filters
- Downloadable filtered data
- Synthetic demonstration dataset

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- OpenPyXL

## Dataset

[UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online-retail)

The application supports retail transaction data containing invoice numbers, product descriptions, quantities, prices, dates and countries.

## Project Workflow

1. Import and validate the dataset.
2. Clean and preprocess the data.
3. Calculate key business metrics.
4. Analyze sales trends and product performance.
5. Display results through an interactive dashboard.

## Installation

Use Python 3.11 or 3.12. Clone the repository and create a virtual environment (macOS/Linux):

```bash
git clone https://github.com/rejan-isufi/retail-sales-dashboard.git
cd retail-sales-dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Input and interpretation

Run without an upload for a clearly labeled synthetic demo. For actual analysis, upload CSV or XLSX with columns `InvoiceNo`, `InvoiceDate`, `Description`, `Quantity`, `UnitPrice` and `Country`. Invalid or missing required values are excluded, along with nonpositive quantities and prices. Gross sales use the supplied currency and exclude returns. No cost or net-profit data is assumed. The sample data is not from a real client.

## Repository structure

| File | Purpose |
| --- | --- |
| `app.py` | Main application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local environments, data and secrets |
| `tests/test_smoke.py` | Basic automated smoke tests |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Testing

```bash
python -m unittest discover -s tests -v
```

The [Actions tab](https://github.com/rejan-isufi/retail-sales-dashboard/actions) shows automated test runs. Smoke tests check basic behavior, not production readiness.

## Future Improvements

- SQL database integration
- Advanced date filters
- Returns analysis
- Automated data validation
- Cloud deployment

## Project Status

AI-assisted learning project. End-to-end testing and real-data evaluation are pending. Revenue excludes returns and does not represent net profit.

## Author

Rejan Isufi | Data Science & Artificial Intelligence Student

[GitHub Profile](https://github.com/rejan-isufi)
