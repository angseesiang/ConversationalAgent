import pandas as pd


class DataPreprocessor:
    """Class for data loading and preprocessing."""

    def load_data(self, filepath: str) -> pd.DataFrame:
        """
        Load data from a CSV file.

        Args:
            filepath (str): Path to the data file.

        Returns:
            pd.DataFrame: Loaded data.
        """
        data = pd.read_csv(filepath)
        return data

    def preprocess_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Preprocess the data by cleaning and normalizing.

        Args:
            data (pd.DataFrame): Raw data.

        Returns:
            pd.DataFrame: Preprocessed data.
        """
        # Remove missing rows
        data = data.dropna()

        # If a 'text' column is present, normalize it
        if "text" in data.columns:
            data["text"] = data["text"].astype(str).str.lower()

        return data

