import csv
from collections import Counter

with open("Graceonly waters plot points.csv") as f:
    reader = csv.reader(f)
    labels = [row[-1] for row in reader if row]

print(Counter(labels).most_common(20))
