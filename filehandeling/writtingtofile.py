# python writting files (.txt,.json,.csv)
import os
import json

txt_data = " I like coding"

file_path = "output.txt"


# for relative that means in the same directory
with open(file_path, "w") as file:
    file.write(txt_data)
    print(f"txt file {file_path} was created ")


abs_file_path = "C:\\Users\\Rdhak\\Desktop\\output.txt"

with open(abs_file_path, "w") as file:
    file.write(txt_data)
    print(f"txt file {file_path} was created also in desktop")


# another way to create file in desktop
desktop = os.path.join(os.path.expanduser("~"), "Desktop", "pythonfileWritting.txt")

with open(desktop, "a") as file:
    file.write("\n hello i am writting from python code using expanduser function")
    print("succcessfully appended at desktop")

try:
    with open(desktop, "x") as file:
        file.write("hello i am writting from python code using expanduser function")
        print("succcessfully appended at desktop")
except FileExistsError:
    print("that file already exists")


# file_path1 = "hello.tx"

# if os.path.exists(file_path1):
#     print("yes the file exits in", file_path.capitalize())
# else:
#     print("the file doesnot exists")


# writting a list of employee to the file
empList = ["ram", "hari", "nukesh", "geeta"]

with open(abs_file_path, "w") as file:
    for emp in empList:
        file.write(emp + "\n")
        print("success")

desktopfile = os.path.join(
    os.path.expanduser("~"), "Desktop", "pythonfileWritting.json"
)
employee = {"name": "ram", "age": 20, "job": "cook"}

try:
    with open(desktopfile, "w") as file:
        json.dump(employee, file, indent=4)
        print("json file created at desktop")
except Exception:
    print("something went ")

import csv

# working with csv files
employeeList = [
    ["Name", "Age", "Job"],
    ["Ram", 30, "cook"],
    ["Hari", 24, "umemployeed"],
    ["narayan", 23, "manager"],
]


csvfile = "demo.csv"
try:
    with open(csvfile, "w") as file:
        writer = csv.writer(file)
        # for row in employeeList:
        #     writer.writerow(row)
        writer.writerows(employeeList)
        print("csv file created at same directory")
except Exception:
    print("something went wrong")
