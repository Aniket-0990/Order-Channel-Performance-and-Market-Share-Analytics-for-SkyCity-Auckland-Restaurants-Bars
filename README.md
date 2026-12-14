# SkyCity Auckland Order Channel Analytics
1,696 restaurants, 4 order channels. EDA, risk flags, a simple ML model and a Streamlit dashboard.

## Run
    pip install -r requirements.txt
    python analysis.py      # checks, tables, charts in outputs/
    python model.py         # predicts profit margin
    streamlit run app.py    # dashboard in your browser

    jupyter notebook analysis_notebook.ipynb   # step-by-step lesson

## Files
common.py (shared functions), data/restaurants.csv, reports/
