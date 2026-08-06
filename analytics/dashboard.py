from analytics.statistics import Statistics
from analytics.scan_statistics import ScanStatistics


class Dashboard:

    def __init__(self, dataset):

        self.stats = Statistics(dataset)

        self.scan = ScanStatistics()

    def get_dashboard_data(self):

        return {

            "Dataset Samples":
                self.stats.total_samples(),

            "Top Malware":
                self.stats.top_family(),

            "Top File Type":
                self.stats.top_file_type(),

            "Total Scans":
                self.scan.total_scans(),

            "Malware Detected":
                self.scan.malware_detected(),

            "Safe Files":
                self.scan.safe_files(),

            "Detection Rate":
                self.scan.detection_rate(),

            "Average Scan Time":
                self.scan.average_scan_time()
        }