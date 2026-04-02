import shutil
import os
from datetime import datetime

source = input("Enter source folder: ")
destination = input("Enter destination folder: ")

if not os.path.isdir(source):
    print("Invalid source folder")
else:
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_folder = os.path.join(destination, f"backup_{timestamp}")

    try:
        shutil.copytree(source, backup_folder)
        print(f"Backup created: {backup_folder}")
    except Exception as e:
        print("Error:", e)
