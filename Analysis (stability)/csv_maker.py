import csv

colums = [
    'sample', 'dye', 'time (d)', 'TSI', 'inter ratio', 'intens low', 'intens upp', 'intens ratio', 'avg slope low', 'avg slope upp', 'fwhm',\
    'prom', 'back', 'back_sec', 'buffer_low_one', 'buffer_low_two', 'buffer_upp_one', 'buffer_upp_two'
]

colums = ['sample', 'dye','time (d)','TSI','intens full']

colums = ['oil','time', 'tau90']

oil_l = ['50 cst', '500 cst', '750 cst', '1000 cst', 'AR', 'AP']
for oil in oil_l:
    with open(
            rf"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Analysis Laser\tau90s {oil}.csv",
            "w",
            newline="",
            encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(colums)
