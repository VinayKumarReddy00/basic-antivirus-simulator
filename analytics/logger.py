import csv
import os
from datetime import datetime


class ScanLogger:

    def __init__(self):

        self.log_file = "logs/scan_logs.csv"

        os.makedirs("logs", exist_ok=True)

        if not os.path.exists(self.log_file):

            with open(self.log_file, "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "scan_date",
                    "file_name",
                    "sha256",
                    "result",
                    "malware_family",
                    "threat_level",
                    "file_type",
                    "scan_time"
                ])

    def log_scan(
            self,
            file_name,
            sha256,
            result,
            malware_family,
            threat_level,
            file_type,
            scan_time
    ):

        with open(self.log_file, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                file_name,
                sha256,
                result,
                malware_family,
                threat_level,
                file_type,
                scan_time
            ])