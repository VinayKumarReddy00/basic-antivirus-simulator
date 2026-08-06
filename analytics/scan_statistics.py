import pandas as pd


class ScanStatistics:

    def __init__(self):

        self.df = pd.read_csv("logs/scan_logs.csv")

    def total_scans(self):

        return len(self.df)

    def malware_detected(self):

        return len(self.df[self.df["result"] == "Malware"])

    def safe_files(self):

        return len(self.df[self.df["result"] == "Safe"])

    def detection_rate(self):

        total = self.total_scans()

        if total == 0:

            return 0

        return round(
            (self.malware_detected() / total) * 100,
            2
        )

    def average_scan_time(self):

        if len(self.df) == 0:

            return 0

        return round(
            self.df["scan_time"].astype(float).mean(),
            2
        )