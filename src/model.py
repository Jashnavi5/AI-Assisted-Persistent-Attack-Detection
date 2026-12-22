from sklearn.ensemble import RandomForestClassifier
import joblib
import os


def create_model():

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    return model


def save_model(model, path="models/attack_model.pkl"):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    joblib.dump(model, path)

    print("Model saved successfully")


def load_model(path="models/attack_model.pkl"):

    if not os.path.exists(path):
        print("Model not found")
        return None

    return joblib.load(path)
