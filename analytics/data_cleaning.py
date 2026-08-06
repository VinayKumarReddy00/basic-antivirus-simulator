import pandas as pd


class DataCleaner:

    def __init__(self, dataset_path):
        self.dataset_path = dataset_path

    def clean_dataset(self):

        df = pd.read_csv(self.dataset_path)

        # Remove duplicate hashes
        df = df.drop_duplicates(subset="sha256")

        # Remove empty values
        df = df.dropna()

        # Remove unwanted spaces
        df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

        # Save cleaned dataset
        df.to_csv(self.dataset_path, index=False)

        return df