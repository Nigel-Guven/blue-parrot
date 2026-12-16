
import csv

def read_csv(filename):
    objects = []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            objects.append(row)

    return objects
