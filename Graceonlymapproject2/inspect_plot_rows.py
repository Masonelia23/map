import csv

plot_rows = []
with open("GRACE-WATERS-POINTS 2.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) >= 5 and row[4].strip().upper() == "PLOT":
            plot_rows.append(row)

for i in range(0, 50, 5):
    print(plot_rows[i])
print('---')
for i in range(200, 210):
    print(plot_rows[i])
