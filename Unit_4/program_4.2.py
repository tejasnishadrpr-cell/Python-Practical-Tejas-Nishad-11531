import csv
import json
import xml.etree.ElementTree as ET

data = [
    [1, "Amit", "CSE", 85, "Pass"],
    [2, "Ravi", "IT", 70, "Pass"],
    [3, "Neha", "CSE", 95, "Pass"],
    [4, "Raj", "IT", 40, "Fail"],
    [5, "Simran", "CSE", 60, "Pass"],
    [6, "John", "IT", 80, "Pass"],
    [7, "Aman", "CSE", 55, "Pass"],
    [8, "Riya", "IT", 90, "Pass"],
    [9, "Karan", "CSE", 75, "Pass"],
    [10, "Priya", "IT", 65, "Pass"]
]

with open("data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(data)

with open("data.csv") as f:
    records = list(csv.DictReader(f))

scores = [int(r["Score"]) for r in records]

print("Mean:", sum(scores)/len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

clean = [r for r in records if int(r["Score"]) >= 60]

with open("data.json", "w") as f:
    json.dump(clean, f, indent=4)

root = ET.Element("Students")

for r in clean:
    student = ET.SubElement(root, "Student")
    for k, v in r.items():
        ET.SubElement(student, k).text = v

ET.ElementTree(root).write("data.xml")

html = "<table border='1'>"
for r in clean:
    html += "<tr>" + "".join("<td>"+v+"</td>" for v in r.values()) + "</tr>"
html += "</table>"

with open("report.html", "w") as f:
    f.write(html)