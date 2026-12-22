import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from src.model import create_model, save_model


def train_model(features, labels):

    X = np.array(features)
    y = np.array(labels)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    model = create_model()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Model Accuracy:", accuracy * 100, "%")

    save_model(model)

    return model
