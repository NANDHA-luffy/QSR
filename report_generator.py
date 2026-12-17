import os
 
 
def generate_report(report_lines):
 
    os.makedirs("reports", exist_ok=True)
 
    with open(
        "reports/mismatch_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
 
        for line in report_lines:
            file.write(str(line) + "\n")
 
    return "reports/mismatch_report.txt"