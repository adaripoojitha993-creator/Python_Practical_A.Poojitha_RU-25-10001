# Structured Data ETL Pipeline (CSV → JSON & XML)


import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

# STEP 1: Create CSV file with 10 student records

students = [
    ["101", "Aarav", "CSE", 85, "Pass"],
    ["102", "Priya", "AIML", 92, "Pass"],
    ["103", "Rahul", "CSE", 65, "Pass"],
    ["104", "Sneha", "AIML", 95, "Pass"],
    ["105", "Karan", "ECE", 55, "Fail"],
    ["106", "Ananya", "CSE", 78, "Pass"],
    ["107", "Rohan", "ECE", 88, "Pass"],
    ["108", "Meera", "AIML", 72, "Pass"],
    ["109", "Arjun", "CSE", 45, "Fail"],
    ["110", "Diya", "ECE", 90, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

print("CSV file created successfully!")

# STEP 2: Read CSV file

records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Score"] = int(row["Score"])
        records.append(row)

print("\nTotal Records:", len(records))

# STEP 3: Calculate summary statistics

scores = [student["Score"] for student in records]

print("\nOverall Statistics")
print("Mean Score:", mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))
print("Total Students:", len(records))

# STEP 4: Calculate statistics group-wise by branch

group_data = defaultdict(list)

for student in records:
    group_data[student["Branch"]].append(student["Score"])

print("\nBranch-wise Statistics")

for branch, branch_scores in group_data.items():
    print("\nBranch:", branch)
    print("Mean:", round(mean(branch_scores), 2))
    print("Minimum:", min(branch_scores))
    print("Maximum:", max(branch_scores))
    print("Count:", len(branch_scores))

# STEP 5: Filter students using threshold

threshold = 70

filtered_records = [
    student for student in records
    if student["Score"] >= threshold
]

print("\nStudents scoring", threshold, "or above:")
for student in filtered_records:
    print(student["Name"], student["Score"])

# STEP 6: Export filtered data to JSON

json_data = {
    "title": "Student Performance Report",
    "threshold": threshold,
    "total_qualified": len(filtered_records),
    "students": filtered_records
}

with open("students.json", "w") as file:
    json.dump(json_data, file, indent=4)

print("\nJSON file created successfully!")

# STEP 7: Export filtered data to XML

root = ET.Element("Students")

for student in filtered_records:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("XML file created successfully!")

# STEP 8: Export filtered data to HTML

with open("students.html", "w") as file:

    file.write("""
    <html>
    <head>
        <title>Student Performance Report</title>
        <style>
            body {
                font-family: Arial;
                background-color: #f2f2f2;
                padding: 20px;
            }

            h2 {
                text-align: center;
                color: darkblue;
            }

            table {
                width: 80%;
                margin: auto;
                border-collapse: collapse;
                background-color: white;
            }

            th, td {
                border: 1px solid black;
                padding: 10px;
                text-align: center;
            }

            th {
                background-color: lightblue;
            }
        </style>
    </head>
    <body>
        <h2>Student Performance Report</h2>
        <table>
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Branch</th>
                <th>Score</th>
                <th>Status</th>
            </tr>
    """)

    for student in filtered_records:
        file.write("<tr>")

        for key in ["ID", "Name", "Branch", "Score", "Status"]:
            file.write(f"<td>{student[key]}</td>")

        file.write("</tr>")

    file.write("""
        </table>
    </body>
    </html>
    """)

print("HTML report created successfully!")

print("\nETL Pipeline completed successfully!")
