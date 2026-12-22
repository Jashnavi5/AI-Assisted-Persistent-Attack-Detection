import pandas as pd

def extract_features(data):

    # Select numerical network features
    features = data.select_dtypes(
        include=["int64", "float64"]
    )

    # Remove target columns if present
    features = features.drop(
        columns=["Label"],
        errors="ignore"
    )

    return features


def extract_labels(data):

    if "Label" not in data.columns:
        raise ValueError("Label column not found")

    labels = data["Label"]

    return labels
