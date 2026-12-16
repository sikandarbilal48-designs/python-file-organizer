import os
import shutil

FOLDER = "test folder"

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".cv"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
}

def get_category(ext):
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Others"

def organize():
    folder = input("Enter folder path: ").strip()
    if not os.path.isdir(folder):
        print("Folder not found.")
        return

    count = 0
    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        if os.path.isfile(path):
            ext = os.path.splitext(file)[1].lower()
            category = get_category(ext)
            target = os.path.join(folder, category)
            os.makedirs(target, exist_ok=True)
            dest = os.path.join(target, file)
            if os.path.exists(dest):
                print(f"Skipped {file} (already exists)")
                continue
            try:
                shutil.move(path, dest)
                print(f"Moved {file} -> {category}")
                count += 1
            except Exception as e:
                print(f"Error moving {file}: {e}")
    print(f"Done. {count} files organized.")

organize()