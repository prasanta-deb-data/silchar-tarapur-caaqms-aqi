import os

# ==============================
# CONFIGURATION
# ==============================
BASE_DIR = r"C:\Portfolio"   # Change only if needed
PROJECT_NAME = "silchar-tarapur-caaqms-aqi"

# ==============================
# FOLDER STRUCTURE
# ==============================
folders = [
    "data/raw",
    "data/processed",
    "notebooks",
    "src",
    "config",
    "logs",
    "outputs/figures",
    "outputs/reports"
]

files = {
    "src/ingestion.py": "",
    "src/cleaning.py": "",
    "src/aqi_calculation.py": "",
    "src/analysis.py": "",
    "src/utils.py": "",
    "config/config.yaml": "# Configuration file\n",
    "README.md": "# Air Quality Index (AQI) Analysis – Silchar Tarapur CAAQMS\n",
    "requirements.txt": "pandas\nnumpy\nmatplotlib\nseaborn\nopenpyxl\n",
    ".gitignore": """# Ignore raw & processed data
data/raw/
data/processed/

# Ignore logs & outputs
logs/
outputs/

# Ignore notebooks checkpoints
.ipynb_checkpoints/

# Ignore virtual environments
venv/
.env/

# Ignore OS files
.DS_Store
Thumbs.db
"""
}

# ==============================
# CREATE PROJECT
# ==============================
project_path = os.path.join(BASE_DIR, PROJECT_NAME)
os.makedirs(project_path, exist_ok=True)

for folder in folders:
    os.makedirs(os.path.join(project_path, folder), exist_ok=True)

for file_path, content in files.items():
    full_path = os.path.join(project_path, file_path)
    if not os.path.exists(full_path):
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

print("✅ GitHub-ready project structure created!")
print(f"📁 Location: {project_path}")
