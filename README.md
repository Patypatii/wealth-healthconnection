# The Wealth-Health Connection: Global Insights from World Bank Data

This project explores the relationship between a country's economic status (GDP per capita) and the lifespan of its citizens (Life Expectancy).

## Project Structure

```text
project/
│
├── data/
│   ├── raw/           # Raw CSV files from World Bank API
│   └── cleaned/       # Cleaned CSV files (Regex applied)
│
├── notebooks/
│   ├── 01_data_acquisition.ipynb         # Data cleaning (Regex)
│   ├── 02_numpy_matplotlib_analysis.ipynb # Distributions (NumPy)
│   └── 03_pandas_hypothesis_testing.ipynb  # Hypothesis testing (Pandas)
│
├── scripts/
│   ├── fetch_world_bank_data.py           # API Fetcher Script
│   └── generate_report_assets.py          # Report Generation Utility
│
├── final_report/
│   ├── graphs/        # High-resolution PNG exports
│   └── income_bracket_summary.csv        # Final statistical table
│
├── presentation/
│   └── presentation_slides.md             # Project presentation
│
├── docs/
│   └── data_source_description.md         # API Metadata
│
└── README.md
```

## How to Run

1.  **Environment**: Ensure you have `pandas`, `numpy`, `matplotlib`, `seaborn`, and `requests` installed.
2.  **Full Pipeline**: To fetch data and generate all report assets (graphs and cleaned CSVs), run:
    ```bash
    python project/scripts/fetch_world_bank_data.py
    python project/scripts/generate_report_assets.py
    ```
3.  **Exploration**: Open the Jupyter notebooks in `project/notebooks/` to see the logic in detail.

## Key Findings

- Countries in higher GDP quantiles consistently show higher life expectancy.
- Premium visualizations (Violin/Strip plots) show that high-income countries have significantly more consistent health outcomes.
