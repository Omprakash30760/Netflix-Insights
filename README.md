
# Netflix Insights

An end-to-end Data Science and interactive
content intelligence dashboard built with Python,
Pandas, Plotly and Streamlit.

## Live Demo

🚀 [Launch Netflix Insights Dashboard](https://netflix-insights-aqpgrcyplt3tbd9kefwp3f.streamlit.app/)

Explore the interactive dashboard with dynamic filters, 
geographic insights, content analytics and advanced search.

## Overview

Netflix Insights transforms historical Netflix
catalog data into meaningful analytical insights
through a modular, interactive web application.

The project covers the complete Data Science
lifecycle, including data cleaning, feature
engineering, exploratory data analysis, business
intelligence, application development and
automated testing.

## Project Highlights

- 8,807 unique content titles
- 6,131 movies and 2,676 TV shows
- 122 country labels
- 42 genre labels
- 20 engineered features
- 32 total analytical columns
- 14 interactive visualizations
- 6 dashboard pages
- 5 global filters
- 59 automated tests

## Dashboard Features

- Interactive catalog overview
- Dynamic KPI metrics and analytical insights
- Genre and maturity rating analysis
- Global geographic visualization
- Release and catalog addition trends
- Monthly content addition heatmap
- Movie duration and TV season analysis
- Actor and director rankings
- Advanced multi-field search
- Dynamic filtering and sorting
- Table pagination
- Individual title exploration
- CSV dataset downloads

## Screenshots

### Catalog Overview

![Overview](screenshots/overview.png)

### Content Analysis

![Content Analysis](screenshots/content-analysis.png)

### Geographic Insights

![Geographic Insights](screenshots/geographic-insights.png)

### Content Explorer

![Content Explorer](screenshots/content-explorer.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Plotly | Interactive visualization |
| Streamlit | Web interface |
| Pytest | Automated testing |
| Git | Version control |

## Data Pipeline

Raw Dataset
    → Data Cleaning
    → Feature Engineering
    → Advanced EDA
    → Business Insights
    → Interactive Dashboard

## Installation

Python 3.12 is recommended.

Clone this repository and navigate into the
directory containing app.py.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501

## Reproduce the Data Pipeline

```bash
python cleaning.py
python feature_engineering.py
python advanced_eda.py
python business_insights.py
```

## Testing

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Execute automated tests:

```bash
python -m pytest tests -v
```

Check dependencies:

```bash
python -m pip check
python -m pip_audit
```

Run performance benchmarks:

```bash
python benchmark.py
```

## Key Analytical Findings

- Movies represent 69.62% of the dataset.
- TV shows represent 30.38%.
- Average movie duration is 99.56 minutes.
- Average TV show season count is 1.76.
- International Movies is the leading genre label.
- United States is the most frequently associated
  country.
- 2019 recorded the highest number of additions
  among the compared intervening calendar years.

## Limitations

The dataset represents a historical catalog
snapshot through September 2021.

It does not contain current Netflix availability,
watch hours, subscriber statistics, revenue or
audience engagement information.

Multi-country and multi-genre associations are
counted under each applicable category.

## Dataset and Attribution

Dataset source: [Insert verified original source]

Dataset license: [Insert verified license or terms]

Third-party logos and trademarks belong to their
respective owners.

Netflix Insights is an independent educational
portfolio project and is not affiliated with Netflix.

## Developer

Om Prakash Jena

Data Science | Python | Analytics | Software Development
