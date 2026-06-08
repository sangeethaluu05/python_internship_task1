import os
import shutil

source_folder = "downloads"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"]
}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
        extension = os.path.splitext(filename)[1].lower()

        for folder, extensions in file_types.items():
            if extension in extensions:
                destination_folder = os.path.join(source_folder, folder)

                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder)

                shutil.move(
                    file_path,
                    os.path.join(destination_folder, filename)
                )

                print(f"Moved {filename} to {folder}")
                break

print("Files organized successfully!")