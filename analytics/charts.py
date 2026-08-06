import pandas as pd
import matplotlib.pyplot as plt
import os


class Charts:

    def __init__(self, dataset):

        self.df = pd.read_csv(dataset)

        os.makedirs("reports/charts", exist_ok=True)

    def malware_family_chart(self):

        self.df["malware_family"].value_counts().plot(kind="bar")

        plt.title("Malware Family Distribution")

        plt.xlabel("Malware Family")

        plt.ylabel("Count")

        plt.tight_layout()

        plt.savefig("reports/charts/malware_family.png")

        plt.close()

    def threat_level_chart(self):

        self.df["threat_level"].value_counts().plot(kind="pie", autopct="%1.1f%%")

        plt.ylabel("")

        plt.title("Threat Level Distribution")

        plt.tight_layout()

        plt.savefig("reports/charts/threat_level.png")

        plt.close()

    def file_type_chart(self):

        self.df["file_type"].value_counts().plot(kind="bar")

        plt.title("File Type Distribution")

        plt.tight_layout()

        plt.savefig("reports/charts/file_type.png")

        plt.close()
def scan_results_chart(self):

    import pandas as pd

    df = pd.read_csv("logs/scan_logs.csv")

    df["result"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.title("Safe vs Malware")

    plt.ylabel("")

    plt.tight_layout()

    plt.savefig("reports/charts/scan_results.png")

    plt.close()


def daily_scan_chart(self):

    import pandas as pd

    df = pd.read_csv("logs/scan_logs.csv")

    if len(df) == 0:
        return

    df["scan_date"] = pd.to_datetime(df["scan_date"])

    df.groupby(df["scan_date"].dt.date).size().plot(kind="line", marker="o")

    plt.title("Daily Scan Trend")

    plt.xlabel("Date")

    plt.ylabel("Scans")

    plt.tight_layout()

    plt.savefig("reports/charts/daily_scans.png")

    plt.close()