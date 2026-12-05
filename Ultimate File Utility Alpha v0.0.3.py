# The Ultimate File Manager

import os
import os.path
import shutil
import glob
import datetime
import getpass
import sys

print("""Welcome to the Ultimate File Manager Utility!
Please select the action you want to perform:

1: Basic Backup
2: Automatic Downloads directory sort
3: Custom patern
4: Duplicate File Scanner""")

selection = input()
user = getpass.getuser()

# Backup
if selection == "1":

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H-%M-%S")

    folder_to_backup = input(r"Which directory do you want to backup? ")
    where_to_backup = input(r"Where do you want to store the current backup? ")

    ask_to_zip = input("Do you want the backup to be compressed?: ")
    if ask_to_zip.casefold() == "yes":
        archival_folder = os.path.join(where_to_backup, timestamp)
        shutil.make_archive(archival_folder, 'zip', folder_to_backup)

    elif ask_to_zip.casefold() == "no":
        backed_up_folder = os.path.join(where_to_backup, timestamp)
        backup = shutil.copytree(
            folder_to_backup, backed_up_folder)

    else:
        print("Unrecognized input, exiting program...")
        sys.exit


# Downloads Folder Sort
if selection == "2":

    folder = input("What folder to sort? ")
    if folder == "":
        folder = rf"C:\\Users\{user}\Downloads"

    dest_folder = rf"C:\\Users\{user}\Desktop"
    extensions = ["*.pdf", ".txt", "*.zip", "*.jpg", "*.jpeg", "*.png"]

    for ext in extensions:
        pattern = os.path.join(folder, ext)
        for file_path in glob.glob(pattern):
            shutil.move(file_path, dest_folder)


# Custom Pattern
if selection == "3":

    unsorted_folder = input(r"Enter the full directory path: ")
    sorted_folder = input(r"Enter the full destination path: ")

    # Default directories
#    if unsorted_folder == "":
#        unsorted_folder = fr"C:\Users\{user}\Desktop\File Organizer - Unsorted Files"
#    if sorted_folder == "":
#        sorted_folder = fr"C:\Users\{user}\Desktop\File Organizer - Sorted Files"

    pattern = input("Please provide a filetype pattern: (e.g. *.txt) ")
    search_path = os.path.join(unsorted_folder, pattern)

    # Find and move each file
    for file_path in glob.glob(search_path):
        print(f"Moving {file_path} -> {sorted_folder}")
        shutil.move(file_path, sorted_folder)
        print(f"Moved: {file_path}")


# Duplicate File Scanner
if selection == "4":
    first_folder = input("Please select the first directory to scan: ")
    second_folder = input("Please select the second directory to scan: ")

    files_one = os.listdir(first_folder)
    files_two = os.listdir(second_folder)

    view = input("Do you want to view each directory's contents?: (Yes/No) ")

    if view == "Yes":
        print("Folder One Files: ", files_one)
        print("Folder Two Files: ", files_two)

    set_one = set(files_one)
    set_two = set(files_two)

    duplicates = set_one.intersection(set_two)

    if duplicates:
        print("Duplicate files found: ")
        for file in duplicates:
            print(f"- {file}")
    else:
        print("No duplicates found.")
