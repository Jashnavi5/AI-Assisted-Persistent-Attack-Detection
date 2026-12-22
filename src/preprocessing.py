import pandas as pd

def load_dataset(file_path):
    data = pd.read_csv(file_path)
    return data


def clean_dataset(data):
    # Remove duplicate records
    data = data.drop_duplicates()

    # Replace infinite values
    data = data.replace([float("inf"), float("-inf")], 0)

    # Remove rows containing missing values
    data = data.dropna()

    return data


def preprocess_dataset(file_path):
    data = load_dataset(file_path)
    data = clean_dataset(data)

    print("Dataset preprocessing completed")
    print("Dataset shape:", data.shape)

    return data
