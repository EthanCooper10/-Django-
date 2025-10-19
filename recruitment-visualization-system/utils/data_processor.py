from typing import List, Dict
import pandas as pd

class DataProcessor:
    def __init__(self, data: pd.DataFrame):
        self.data = data

    def clean_data(self) -> pd.DataFrame:
        """Clean the data by removing duplicates and handling missing values."""
        self.data.drop_duplicates(inplace=True)
        self.data.fillna(method='ffill', inplace=True)
        return self.data

    def filter_data(self, criteria: Dict) -> pd.DataFrame:
        """Filter the data based on given criteria."""
        filtered_data = self.data
        for key, value in criteria.items():
            filtered_data = filtered_data[filtered_data[key] == value]
        return filtered_data

    def aggregate_data(self, group_by: List[str], agg_func: Dict) -> pd.DataFrame:
        """Aggregate the data based on specified columns and aggregation functions."""
        return self.data.groupby(group_by).agg(agg_func).reset_index()

    def export_to_csv(self, file_path: str) -> None:
        """Export the processed data to a CSV file."""
        self.data.to_csv(file_path, index=False)