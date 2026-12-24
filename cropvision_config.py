from pathlib import Path
import os


# ==========================================
# CROPVISION AI 3.0 CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent


# ==========================================
# MODEL CONFIGURATION
# ==========================================

# New AgriSmart model
AGRISMART_MODEL_PATH = BASE_DIR / "model.pt"

# Existing 39-class model (keep as backup)
OLD_MODEL_PATH = BASE_DIR / "plant_disease_model_1_latest.pt"

# Model device
DEVICE = "cpu"


# ==========================================
# IMAGE CONFIGURATION
# ==========================================

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

MAX_IMAGE_SIZE_MB = 10
MAX_CONTENT_LENGTH = MAX_IMAGE_SIZE_MB * 1024 * 1024

UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATABASE_PATH = BASE_DIR / "cropvision.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"


# ==========================================
# FLASK CONFIGURATION
# ==========================================

SECRET_KEY = os.environ.get(
    "CROPVISION_SECRET_KEY",
    "change-this-secret-key-before-deployment"
)

DEBUG = True


# ==========================================
# LANGUAGE CONFIGURATION
# ==========================================

SUPPORTED_LANGUAGES = ["en", "gu"]

DEFAULT_LANGUAGE = "en"


# ==========================================
# PROJECT INFORMATION
# ==========================================

APP_NAME = "CropVision AI"

APP_VERSION = "3.0"

PROJECT_DESCRIPTION = "Smart Crop Intelligence"