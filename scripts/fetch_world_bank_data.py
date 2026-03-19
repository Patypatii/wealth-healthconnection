import requests
import pandas as pd
import os

def fetch_indicator(indicator_code, output_file):
    print(f"Fetching indicator: {indicator_code}...")
    url = f"http://api.worldbank.org/v2/country/all/indicator/{indicator_code}?format=json&per_page=20000"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        # World Bank API returns a list [metadata, data_list]
        if len(data) < 2 or not data[1]:
            print(f"No data returned for {indicator_code}")
            return
            
        records = data[1]
        
        # Flatten the records
        flattened_data = []
        for record in records:
            # Skip if value is None if you want, or keep and handle in cleaning
            flattened_data.append({
                "country_name": record["country"]["value"],
                "country_code": record["countryiso3code"],
                "year": record["date"],
                "value": record["value"]
            })
        
        df = pd.DataFrame(flattened_data)
        df.to_csv(output_file, index=False)
        print(f"Saved to {output_file}")
    except Exception as e:
        print(f"Error fetching {indicator_code}: {e}")

if __name__ == "__main__":
    # Define indicators and titles
    indicators = {
        "NY.GDP.PCAP.CD": "gdp_per_capita.csv",
        "SP.DYN.LE00.IN": "life_expectancy.csv",
        "EN.ATM.CO2E.KT": "co2_emissions_kt.csv",
        "SP.POP.TOTL": "population.csv"
    }
    
    # Path relative to project root
    # Note: If running from project/scripts, raw_dir should be ../data/raw
    # But I'll make it absolute or relative to the workspace for robust execution
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    raw_dir = os.path.join(project_dir, "data", "raw")
    
    os.makedirs(raw_dir, exist_ok=True)
    
    for code, filename in indicators.items():
        output_path = os.path.join(raw_dir, filename)
        fetch_indicator(code, output_path)
