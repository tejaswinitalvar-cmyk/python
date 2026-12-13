# File Organizer using python programming language 

from pathlib import Path
import shutil

# Get the folder path from the user
folder_path = Path(input("Enter folder path: "))

if not folder_path.is_dir():
    print("Folder not found!")

else:
    moved = 0

    # Check every item in the folder
    for file in list(folder_path.iterdir()):

        if file.is_file():

            # Get the file extension
            extension = file.suffix[1:].lower()

            if not extension:
                extension = "No Extension"

            # Create a folder for the extension
            target_folder = folder_path / extension
            target_folder.mkdir(exist_ok=True)

            destination = target_folder / file.name

            # Avoid overwriting existing files
            if destination.exists():
                print("Skipped:", file.name)
                continue

            # Move the file
            shutil.move(str(file), str(destination))
            print("Moved:", file.name, "to", extension)

            moved += 1

    print("\nTotal files organized:", moved)
  
