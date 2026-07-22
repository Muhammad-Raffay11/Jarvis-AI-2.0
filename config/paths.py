from pathlib import Path

# Root directory of the project
ROOT_DIR = Path(__file__).resolve().parent.parent

# Main folders
CONFIG_DIR = ROOT_DIR / "config"
CORE_DIR = ROOT_DIR / "core"
COMMANDS_DIR = ROOT_DIR / "commands"

DATA_DIR = ROOT_DIR / "data"
LOGS_DIR = ROOT_DIR / "logs"
ASSETS_DIR = ROOT_DIR / "assets"

# Database
DATABASE_PATH = DATA_DIR / "jarvis.db"

# Log File
LOG_FILE = LOGS_DIR / "jarvis.log"

# Create folders automatically
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)