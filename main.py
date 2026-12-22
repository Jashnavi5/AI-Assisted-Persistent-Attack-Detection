
from src.preprocessing import preprocess_dataset
from src.train import train_model
from src.evaluation import evaluate_model
from sklearn.model_selection import train_test_split
from src.feature_extraction import extract_features, extract_labels


def main():

    dataset_path = "Darpa.csv"

    print("Loading network dataset...")

    data = preprocess_dataset(dataset_path)

    print("\nPreparing training data...")

    X = extract_features(data)
    y = extract_labels(data)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("\nTraining AI model...")

    from src.model import create_model, save_model

    model = create_model()
    model.fit(X_train, y_train)

    print("\nEvaluating model...")

    predictions = model.predict(X_test)

    evaluate_model(y_test, predictions)

    save_model(model)

    print("\nProject execution completed!")


if __name__ == "__main__":
    main()
