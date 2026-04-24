import json
import hashlib
from datetime import datetime

def register_model(model_path, params: dict):
    with open(model_path, "rb") as f:
        file_hash = hashlib.sha256(f.read()).hexdigest()

    metadata = {
        "timestamp": str(datetime.utcnow()),
        "model_path": model_path,
        "sha256": file_hash,
        "parameters": params
    }

    with open("models/model_registry.json", "a") as reg:
        reg.write(json.dumps(metadata) + "\n")

    print("Model registered with hash:", file_hash)
