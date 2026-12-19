# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 4
# Question Number: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from pathlib import Path
from html import escape

folder = Path(__file__).parent
csv_path = folder / "students.csv"
json_path = folder / "students_cleaned.json"
xml_path = folder / "students_cleaned.xml"
html_path = folder / "students_report.html"

sample_records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Asha", "CSE", "88", "Pass"],
    ["102", "Rahul", "ECE", "72", "Pass"],
    ["103", "Neha", "CSE", "95", "Pass"],
    ["104", "Aman", "ME", "61", "Pass"],
    ["105", "Riya", "ECE", "39", "Fail"],
    ["106", "Kabir", "CSE", "81", "Pass"],
    ["107", "Sara", "ME", "55", "Pass"],
    ["108", "Ishaan", "ECE", "67", "Pass"],
    ["109", "Maya", "CSE", "91", "Pass"],
    ["110", "Arjun", "ME", "44", "Pass"]
]

with open(csv_path, "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(sample_records)

with open(csv_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)

for record in records:
    record["Score"] = int(record["Score"])

threshold = 50
cleaned = [record for record in records if record["Score"] >= threshold]

scores = [record["Score"] for record in records]
branch_summary = {}
for record in records:
    branch = record["Branch"]
    branch_summary.setdefault(branch, []).append(record["Score"])

print("========== CSV DATA SUMMARY ==========")
print("Total records:", len(records))
print("Mean score:", round(statistics.mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))
print("\nBranch-wise count and mean:")
for branch, values in branch_summary.items():
    print(f"{branch}: count={len(values)}, mean={statistics.mean(values):.2f}, "
          f"min={min(values)}, max={max(values)}")
print(f"\nRecords with score >= {threshold}: {len(cleaned)}")

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for record in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in record.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_path, encoding="utf-8", xml_declaration=True)

rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(record[key]))}</td>" for key in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>"
    for record in cleaned
)
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Student Score Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f7fb; }}
h1 {{ color: #17365d; }}
table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #b8c7d9; padding: 10px; text-align: left; }}
th {{ background: #17365d; color: white; }}
tr:nth-child(even) {{ background: #edf2f8; }}
</style>
</head>
<body>
<h1>Student Score Report</h1>
<p>Students with score at least {threshold}.</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}
</table>
</body>
</html>"""
html_path.write_text(html, encoding="utf-8")

print("\nCreated students.csv, students_cleaned.json, students_cleaned.xml and students_report.html")
