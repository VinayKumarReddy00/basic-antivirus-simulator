def write_report(text):

    with open(
        "reports/scan_report.txt",
        "a"
    ) as report:

        report.write(text)
        report.write("\n")