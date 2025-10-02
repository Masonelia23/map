import csv

plot_rows = []
with open("GRACE-WATERS-POINTS 2.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) >= 5 and row[4].strip().upper() == "PLOT":
            plot_rows.append(row)

print("rows", len(plot_rows))
for row in plot_rows[:10]:
    print(row)
