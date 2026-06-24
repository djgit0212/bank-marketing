# Agile Data Science: Bank Marketing Campaign Success Prediction

This project supports the MRTB 2173 Agile Data Science PMA. It uses the UCI Bank Marketing dataset to predict whether a customer will subscribe to a term deposit and to build a simple dashboard for stakeholder decision-making.

## Dataset

- Source: https://archive.ics.uci.edu/dataset/222/bank+marketing
- File used: `data/bank-full.csv`
- Records: 45,211
- Variables: 17
- Target variable: `y`
- Problem type: binary classification and campaign analysis

## Project Structure

```text
agile-data-science-bank-marketing/
  data/
    bank-full.csv
  notebooks/
    01_eda_modeling.ipynb
  app/
    streamlit_app.py
  tests/
    test_data_validation.py
  .github/
    workflows/
      python-ci.yml
  requirements.txt
  README.md
```

## How To Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run data validation:

```bash
python tests/test_data_validation.py
```

Run the Streamlit dashboard:

```bash
streamlit run app/streamlit_app.py
```

## Evidence To Capture For PMA

- GitHub repository screenshot.
- GitHub commit history screenshot.
- GitHub Actions successful workflow run screenshot.
- Output screenshot from `python tests/test_data_validation.py`.
- Streamlit dashboard screenshots showing visualizations, interactive filters, and monitoring metrics.

