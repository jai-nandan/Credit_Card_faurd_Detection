from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "fraud_model.pkl"

MODEL_METRICS = BASE_DIR / "models" / "model_metrics.json"