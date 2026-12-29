from pathlib import Path

# List of the folders

folders = [ "src", "documents", "templates", "static", "scripts", "uploads", "data" ]

# List of files

files = [
    # root files
    "app.py",
    "data_ingestion.py",
    "requirements.txt",
    "Dockerfile",
    "docker-compose.yml",
    ".env",

    # src files
    "src/__init__.py",
    "src/config.py",
    "src/db.py",
    "src/ingestion.py",
    "src/models.py",
    "src/self_rag.py",
    "src/vectorstore.py",
    "src/utils.py",

    # Frontend files
    "templates/index.html",
    "static/style.css",
    "static/app.js"
]

def create_project_structure():
    """
    Create the project structure with the specified folders and files.
   
    """
    print(f"starting...: ")
    # Create folders
    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)
        print(f"Created folder: {folder}")

    # Create files
    for file in files:
        Path(file).touch(exist_ok=True)
        print(f"Created file: {file}")


if __name__ == "__main__":
    create_project_structure()