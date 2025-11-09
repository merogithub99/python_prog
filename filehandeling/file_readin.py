file_path = "output.txt"

# with open(file_path, "a") as file:
#     file.write("\n I like pizza ")
try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("that file not found")


import json

json_file = "jsonfile.json"

try:
    with open(json_file, "r") as file:
        content = json.load(file)
        print(content)
        print(content["name"])
except FileNotFoundError:
    print("that file not found")


import csv

csv_file = "demo.csv"

try:
    with open(csv_file, "r", newline="") as file:
        # content = csv.reader(file)
        reader = csv.DictReader(file)
        for line in reader:
            print(line)
            print(line["Name"])


except FileNotFoundError:
    print("that file not found")
