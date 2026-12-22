import os
import pandas as pd


def create_folder(folder_path):

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print("Folder created:", folder_path)


def load_csv(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    data = pd.read_csv(file_path)

    return data


def get_dataset_info(data):

    print("\nDATASET INFORMATION")
    print("-------------------")

    print("Total rows:", data.shape[0])
    print("Total columns:", data.shape[1])

    print("\nColumn names:")
    print(data.columns.tolist())

    print("\nMissing values:")
    print(data.isnull().sum().sum())

    print("\nDataset preview:")
    print(data.head())


def save_results(results, file_path):

    results.to_csv(file_path, index=False)

    print("Results saved successfully")
