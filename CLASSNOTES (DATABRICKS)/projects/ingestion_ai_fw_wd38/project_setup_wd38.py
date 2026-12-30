
from pathlib import Path
import os

# 1. WORKSPACE PROJECT LOCATION

#Modify this folder with your project path (ensure the prefix with /Workspace)
WORKSPACE_FOLDER = Path("/Workspace/Users/inceptezlabs@gmail.com/deai-2026/projects/ai_fw")

# 2. UNITY CATALOG VOLUME LOCATION
#Modify this volume with your volume path
VOLUME_FOLDER = ("/Volumes/catalog1_dropme/schema1_dropme/volume1_dropme/ai_fw/")

# 3. CREATE WORKSPACE FOLDER
WORKSPACE_FOLDER.mkdir(parents=True, exist_ok=True)

# 4. CREATE .ENV IN WORKSPACE

env_file = WORKSPACE_FOLDER / ".env"

if not env_file.exists():
    env_file.write_text(
        "GEMINI_API_KEY=PASTE_YOUR_GEMINI_API_KEY_HERE\n",
        encoding="utf-8"
    )

# 5. CREATE ONLY DATA FOLDERS IN VOLUME

folders = [
    "landing",
    "data/processing",
    "data/archive",
    "data/error",
    "data/output"
]

print("\nCREATING VOLUME DATA FOLDERS")

for folder in folders:

    folder_path = f"{VOLUME_FOLDER}/{folder}"

    try:
        dbutils.fs.mkdirs(folder_path)

        # Verify folder creation
        dbutils.fs.ls(folder_path)

        print("[CREATED / VERIFIED]", folder_path)

    except Exception as e:
        print("[ERROR]", folder_path)
        print("Reason:", str(e))

# 6. DISPLAY WORKSPACE FILES
print("\nWORKSPACE FILES")

for path in sorted(WORKSPACE_FOLDER.iterdir()):
    print("[DIR]" if path.is_dir() else "[FILE]", path)

# 7. DISPLAY VOLUME DATA FOLDERS
print("\nVOLUME DATA FOLDERS")

for folder in folders:

    folder_path = f"{VOLUME_FOLDER}/{folder}"

    try:
        dbutils.fs.ls(folder_path)
        print("[AVAILABLE]", folder_path)

    except Exception as e:
        print("[NOT AVAILABLE]", folder_path, str(e))

print("\nPROJECT SETUP COMPLETED")