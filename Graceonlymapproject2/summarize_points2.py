import csv

with open("GRACE-WATERS-POINTS 2.csv") as f:
    rows = list(csv.reader(f))

print("rows", len(rows))
print("sample", rows[:5])
print("labels", {row[-1] for row in rows if row})
