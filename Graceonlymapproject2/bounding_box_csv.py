import csv

xs, ys = [], []
with open("Graceonly waters plot points.csv") as f:
    for row in csv.reader(f):
        if len(row) >= 4 and row[0].isdigit():
            xs.append(float(row[1]))
            ys.append(float(row[2]))

print('csv east range', min(xs), max(xs))
print('csv north range', min(ys), max(ys))
