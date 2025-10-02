import csv

with open("Graceonly waters plot points.csv") as f:
    rows = list(csv.reader(f))

print("rows", len(rows))
for row in rows[-5:]:
    print(row)
