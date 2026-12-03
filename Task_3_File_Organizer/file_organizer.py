
import os
import shutil
from pathlib import Path

# AUTOMATED FILE ORGANIZER

# File extension categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Python_Files": [".py"],
    "Excel_Files": [".xls", ".xlsx", ".csv"],
    "Archives": [".zip", ".rar", ".7z"]
}


def get_category(file):
    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    folder = destination.parent
    name = destination.stem
    extension = destination.suffix
    counter = 1

    while True:
        new_path = folder / f"{name}_{counter}{extension}"

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(folder_path):
    folder = Path(folder_path).expanduser().resolve()

    if not folder.exists() or not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    files = [item for item in folder.iterdir() if item.is_file()]

    if not files:
        print("No files found to organize.")
        return

    print("\n========== ORGANIZATION PREVIEW ==========")

    planned_moves = []

    for file in files:
        category = get_category(file)
        destination_folder = folder / category
        destination = get_unique_path(destination_folder / file.name)

        planned_moves.append((file, destination))

        print(f"{file.name}  -->  {category}/{destination.name}")

    print("\nTotal files:", len(planned_moves))

    confirm = input("\nDo you want to organize these files? (yes/no): ")

    if confirm.strip().lower() != "yes":
        print("Organization cancelled.")
        return

    moved = 0

    for source, destination in planned_moves:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))
            print("Moved:", source.name)
            moved += 1

        except OSError as error:
            print(f"Could not move {source.name}: {error}")

    print("\n========== SUMMARY ==========")
    print("Files successfully organized:", moved)
    print("Organization completed!")


if __name__ == "__main__":

    print("======================================")
    print("     AUTOMATED FILE ORGANIZER")
    print("======================================")

    default_folder = Path(__file__).parent / "test_files"

    print("\nDefault test folder:", default_folder)
    folder_input = input(
        "\nEnter folder path (press Enter for test_files): "
    ).strip()

    if not folder_input:
        folder_input = str(default_folder)

    organize_files(folder_input)
