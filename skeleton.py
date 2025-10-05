import os

# Root storage folder
ROOT = r"C:\Users\arunp\Desktop\storage"

# Folder structure definition
FOLDERS = {
    "docker": ["db", "volumes", "images", "containers"],
    "source": ["frontend", "backend"],
    "tests": [
        "selenium",
        "requests",
        "locust",
        "db",
        "reports",
        "screenshots"
    ],
    "monitoring": ["prometheus", "grafana"]
}

# Extra standalone files under tests folder
FILES = ["pytest.ini", "conftest.py", "requirements.txt"]

def create_structure():
    for parent, children in FOLDERS.items():
        parent_path = os.path.join(ROOT, parent)
        os.makedirs(parent_path, exist_ok=True)
        
        for child in children:
            os.makedirs(os.path.join(parent_path, child), exist_ok=True)
    
    # Create standalone files inside tests folder
    tests_path = os.path.join(ROOT, "tests")
    for file in FILES:
        file_path = os.path.join(tests_path, file)
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                f.write("")  # create empty file
    
    print(f"✅ Project structure created under: {ROOT}")

if __name__ == "__main__":
    create_structure()
