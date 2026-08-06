import pandas as pd


class Statistics:

    def __init__(self, dataset_path):
        self.df = pd.read_csv(dataset_path)

    def total_samples(self):
        return len(self.df)

    def malware_family_count(self):
        return self.df["malware_family"].value_counts()

    def threat_level_count(self):
        return self.df["threat_level"].value_counts()

    def file_type_count(self):
        return self.df["file_type"].value_counts()

    def top_family(self):
        return self.df["malware_family"].mode()[0]

    def top_file_type(self):
        return self.df["file_type"].mode()[0]