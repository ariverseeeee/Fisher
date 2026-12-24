from hashlib import sha256
from pathlib import Path
import os, time, json
"""Import all the required modules"""

def restart():
    time.sleep(2.5)

def new():
    choice = input("New search (y/n)? ")
    if choice.upper() == "Y":
        restart()
        return True
    elif choice.upper() == "N":
        return False
    else:
        print("Enter Y or N")

def report():
    report = input("Save report (y/n)? ")
    if report.upper() == "Y":
        return True
    elif report.upper() == "N":
        return False

data = {
    "Hash 1": "",
    "Hash 2": "",
    "Hash Result": "",
    "File": ""
    }

    
banner = """
==================================================

 ███████╗██╗███████╗██╗  ██╗███████╗██████╗ 
 ██╔════╝██║██╔════╝██║  ██║██╔════╝██╔══██╗
 █████╗  ██║███████╗███████║█████╗  ██████╔╝
 ██╔══╝  ██║╚════██║██╔══██║██╔══╝  ██╔══██╗
 ██║     ██║███████║██║  ██║███████╗██║  ██║
 ╚═╝     ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
             GitHub | @ariverseeeee
===================================================
 """

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(banner)
    
    file1 = input("Enter first file name: ")
    file1= Path(file1)

    if not file1.exists():
        print(f"Error: File not found: {file1}")
        restart()
        continue

    elif not file1.is_file():
        print(f"Error: Not a file: {file1}")
        restart()
        continue

    elif file1.exists():
        with open(file1, "rb") as file:
            filedata = file.read()
            hash1 = sha256(filedata).hexdigest()
            data["Hash 1"] = hash1
        
    file2 = input("Enter second file name: ")
    file2 = Path(file2)

    if not file2.exists():
        print(f"Error: File not found: {file2}")
        restart()
        continue

    elif not file2.is_file():
        print(f"Error: Not a file: {file2}")
        restart()
        continue

    elif file2.exists():
        with open(file2, "rb") as file:
            filedata = file.read()
            hash2 = sha256(filedata).hexdigest()
            data["Hash 2"] = hash2

    print("----- COMPARISION TABLE -----")
    print("Hash 1: ", hash1)
    print("Hash 2: ", hash2)

    if hash1 == hash2:
        print("Hash Result: Same")
        data["Hash Result"] = "Same"
        print("File is original")
        data["File"] = "Original"
        if report():
            file_name = input("Enter output filename: ")
            with open(file_name, "w") as file:
                json.dump(data, file, indent = 4)
        if not new():
            break

    elif hash1 != hash2:
        print("Hash Result: Different")
        data["Hash Result"] = "Different"
        print("File is modified")
        data["File"] = "Modified"
        if report():
            file_name = input("Enter output filename: ")
            with open(file_name, "w") as file:
                json.dump(data, file, indent = 4)
        if not new():
            break
