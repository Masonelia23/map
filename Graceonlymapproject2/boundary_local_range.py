import csv
xs, ys = [], []
with open("GRACEWATERS BOUNDARY.csv") as f:
    for row in csv.reader(f):
        if row and row[0].strip().isdigit():
            xs.append(float(row[1]))
            ys.append(float(row[2]))
print("boundary local east range", min(xs), max(xs))
print("boundary local north range", min(ys), max(ys))
