import os

file_path = "E:/python/filehandeling/test.txt"

if os.path.exists(file_path):
    print(f"yes the file location {file_path} exists")
    if os.path.isfile(file_path):
        print("yes its a file not folder")
    elif os.path.isdir(file_path):
        print("its a folder ")
else:
    print("there is no such file ")


# print("current working directory:", os.getcwd())
