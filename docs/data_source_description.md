# Data Source Description

## World Bank Indicators API

The data for this project is sourced from the [World Bank Open Data](https://data.worldbank.org/) via their programmatic API (Version 2).

### Indicators Used:

1.  **GDP per capita (current US$)**
    *   **Code:** `NY.GDP.PCAP.CD`
    *   **Description:** GDP per capita is gross domestic product divided by midyear population.
2.  **Life expectancy at birth, total (years)**
    *   **Code:** `SP.DYN.LE00.IN`
    *   **Description:** Life expectancy at birth indicates the number of years a newborn infant would live if prevailing patterns of mortality at the time of its birth were to stay the same throughout its life.
3.  **Population, total**
    *   **Code:** `SP.POP.TOTL`
    *   **Description:** Total population is based on the de facto definition of population, which counts all residents regardless of legal status or citizenship.

### Acquisition Method:

Data was fetched using a Python script (`project/scripts/fetch_world_bank_data.py`) which makes HTTP GET requests to the World Bank API and flattens the JSON response into CSV format.

### Cleaning:

Regex was used to:
- Strip annotations in brackets from country names.
- Filter out aggregate regions (e.g., "World", "High income") to focus on individual countries.
