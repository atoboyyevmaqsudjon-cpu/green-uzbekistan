# Run Green Uzbekistan locally

## Requirements

- Python 3.10 or newer
- Internet access to retrieve the latest available observations from the World Bank Indicators API

## Setup

1. Clone the repository:
   `git clone https://github.com/atoboyyevmaqsudjon-cpu/green-uzbekistan.git`
2. Enter the project folder:
   `cd green-uzbekistan`
3. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies:
   `python -m pip install -r requirements.txt`
5. Start the application:
   `streamlit run app.py`

Streamlit will print a local URL (usually http://localhost:8501) to open in your browser.

## Tests

Run:

`pytest -q`

The tests validate API-response parsing and do not require a live network connection.

## Data and limitations

The application retrieves data from the World Bank Indicators API for country code UZB. The API provides JSON responses and does not require an API key. Individual indicators may have different reporting periods and source organizations. The application displays the reporting year rather than assuming the latest value represents the current year.

This is an educational prototype. It is not an official monitoring system and does not provide real-time environmental measurements.
