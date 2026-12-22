
import pandas as pd
from src.model import load_model


def detect_attack(network_data):

    # Load trained model
    model = load_model()

    if model is None:
        print("Trained model not found")
        return None

    # Convert input into DataFrame
    data = pd.DataFrame([network_data])

    # Predict network traffic
    prediction = model.predict(data)[0]

    if prediction == 1:
        result = "Attack Detected"
    else:
        result = "Normal Traffic"

    print("Detection Result:", result)

    return result
