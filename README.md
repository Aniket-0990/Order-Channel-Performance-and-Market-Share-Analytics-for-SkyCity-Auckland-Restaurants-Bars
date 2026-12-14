# SkyCity Auckland: Order Channel Performance Analytics

A data science project on how 1,696 Auckland restaurant branches receive orders through In-Store, Uber Eats, DoorDash and Self-Delivery.

## Problem
Restaurants use several order channels but cannot clearly see how much they depend on each one, or which ones earn profit.

## Key findings
- Uber Eats and DoorDash bring **61.2%** of orders, with net profit margins **under 1%**.
- In-Store margin is **26.8%** and Self-Delivery margin is **22.9%**.
- **603 restaurants** get more than 70% of orders from the two delivery apps.
- Channel mix differs by cuisine and segment, but hardly by subregion.

## What is inside
| File | Purpose |
|---|---|
| `analysis_notebook.ipynb` | Step-by-step analysis |
| `analysis.py` | Data checks, tables and charts |
| `model.py` | Linear regression for profit margin |
| `app.py` | Streamlit dashboard |
| `common.py` | Shared functions |
| `data/` | Dataset |
| `outputs/` | Images in png |

## Tools
Python, pandas, numpy, matplotlib, Plotly, Streamlit, Jupyter

## How to run
    pip install -r requirements.txt
    python analysis.py
    python model.py
    streamlit run app.py

On some Windows computers, use `py` in place of `python`, and `py -m` before `pip` and `streamlit`.

## Limitations
The data is a single monthly view, so it shows no trends. The model's high score (R2 0.995) is expected because profit is calculated from the cost columns.

## Author
Aniket Pandit · [Linkedin](https://www.linkedin.com/in/aniket-pandit0990/) · [GitHub](https://github.com/Aniket-0990)


