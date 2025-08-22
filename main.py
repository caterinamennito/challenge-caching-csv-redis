import argparse
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

from cache import Cache

# decorator to check if the data exist on cache or execute the function if not
def cache_data(func):
    def wrapper(self, *args):
        key = f"{func.__name__}:{args}"
        cached_data = self.cache.get_data_from_cache(key)
        if cached_data:
            print(f"🔍 Cache hit for {key}")
            return cached_data
        else:
            print(f"🔍 Cache miss for {key}, executing function...")
            try:
                result = func(self, *args)
                self.cache.save_data_to_cache(key, result)
                return result
            except Exception as e:
                print(f"Error executing {func.__name__}: {e}")
                return None
    return wrapper

class DataProcessor:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.cache = Cache()
        self.data = self._load_data()

    
    def get_average_delay(self, airline):
        airline = airline.upper()

        computed_data = pd.DataFrame.from_dict(self.compute_average_delay())

        if airline not in computed_data['AIRLINE'].unique():
            print(f"❌ Airline {airline} not found in data")
            return None
        avg_delay = computed_data[computed_data['AIRLINE'] == airline]['AVG_ARRIVAL_DELAY'].iloc[0]
        print(f"✈️ Average arrival delay for {airline}: {avg_delay:.2f} minutes")

    @cache_data
    def compute_average_delay(self):
        print("Computing average arrival delay for each airline...")
        
        # Create a DataFrame with airline and avg_arrival_delay columns
        avg_delays = self.data.groupby('AIRLINE')['ARRIVAL_DELAY'].apply(
            lambda x: x.fillna(0).clip(lower=0).mean()
        ).reset_index()
        
        avg_delays.columns = ['AIRLINE', 'AVG_ARRIVAL_DELAY']
        
        # Return the DataFrame for caching
        return avg_delays.to_dict()

    def _load_data(self):
        """Load data from CSV file."""
        if not self.cache.get_data_from_cache("compute_average_delay:()"):
            print(f"Loading data from {self.csv_file}...")
            return pd.read_csv(self.csv_file, low_memory=False)
        else:
            print("Cache is not empty, skipping CSV load.")


def main():
    start = datetime.now()

    # Parse command line arguments

    parser = argparse.ArgumentParser(description="Flight Data Processor")
    parser.add_argument("--airline", type=str, required=True, help="Airline code")
    parser.add_argument("--csv", type=str, help="Path to CSV file")
    args = parser.parse_args()

    processor = DataProcessor(args.csv)
    processor.get_average_delay(args.airline)
    end = datetime.now()
    print(f"⏱️ Time taken: {timedelta(seconds=(end - start).total_seconds())}")



if __name__ == "__main__":
    main()