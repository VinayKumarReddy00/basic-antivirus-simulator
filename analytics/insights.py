from analytics.statistics import Statistics
from analytics.scan_statistics import ScanStatistics


class Insights:

    def __init__(self, dataset):

        self.stats = Statistics(dataset)

        self.scan = ScanStatistics()

    def generate(self):

        return [

            f"Dataset contains {self.stats.total_samples()} malware samples.",

            f"Most common malware family is {self.stats.top_family()}.",

            f"Most targeted file type is {self.stats.top_file_type()}.",

            f"Total files scanned: {self.scan.total_scans()}.",

            f"Malware detected: {self.scan.malware_detected()}.",

            f"Detection rate: {self.scan.detection_rate()}%."
        ]