import numpy as np
from pathlib import Path
import csv

oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst', 'AR', 'AP']
for oil in oil_l[4:]:
    for percentage in range(10, 91, 10):
        with open(
                rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\Session 1\{oil}\{percentage}%.csv",
                'r') as csvfile:
            reader = list(csv.reader(csvfile))

            time = reader[-1][2]
            TSI = reader[-1][3]

            colums = [percentage, time, '', TSI, '']

            with open(
                    rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\end values {oil}.csv",
                    "a",
                    newline="",
                    encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(colums)
