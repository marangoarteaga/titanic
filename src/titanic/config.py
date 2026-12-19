import os
from pathlib import Path

ROOT = Path(os.environ.get("TITANIC_HOME", Path(__file__).resolve().parents[2]))
RAW_DATA = ROOT / "data" / "raw" / "train.csv"
MODELS_DIR = ROOT / "models"
MODEL_PATH = MODELS_DIR / "models.joblib"
LOG_DIR = ROOT / "logs"

TARGET = "Suvived"
NUMERIC_COLS = ["Age", "Fare", "SibSp", "Parch"]
CATEGORICAL_COLS = ["Pclass", "Sex", "Embarked"]
FEATURE_COLS = NUMERIC_COLS + CATEGORICAL_COLS

SEED = 42