import csv

colums = ['oil', 'time (d)', 'mu', 'sigma']
oil = '1000 AR'
with open(
        rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis D over time\{oil}.csv",
        "w",
        newline="",
        encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(colums)
