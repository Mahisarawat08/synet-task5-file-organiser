import os
import shutil

folder_path = input("Enter folder path: ").strip()

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Presentations": [".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Python Files": [".py"]
}

for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):

        extension = os.path.splitext(file)[1].lower()

        moved = False

        for folder, extensions in file_types.items():

            if extension in extensions:

                destination = os.path.join(folder_path, folder)

                os.makedirs(destination, exist_ok=True)

                shutil.move(file_path, os.path.join(destination, file))

                print(f"{file}  ➜  {folder}")

                moved = True
                break

        if not moved:

            others = os.path.join(folder_path, "Others")
            os.makedirs(others, exist_ok=True)

            shutil.move(file_path, os.path.join(others, file))

            print(f"{file}  ➜  Others")

print("\n✅ Files Organized Successfully!")