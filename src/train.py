
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from src.feature_extraction import extract_features, extract_labels
from src.model import create_model, save_model


def train_model(data):

    X = extract_features(data)
    y = extract_labels(data)

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Create model
    model = create_model()

    # Train model
    model.fit(X_train, y_train)

    # Predict results
    predictions = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, predictions)

    print("Training completed")
    print("Accuracy:", accuracy * 100, "%")

    # Save model
    save_model(model)

    return model
