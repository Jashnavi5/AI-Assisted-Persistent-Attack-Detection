from src.preprocessing import preprocess_image
from src.feature_extraction import extract_features
from src.model import load_model

def detect_image(image_path):

    # Preprocess image
    image = preprocess_image(image_path)

    if image is None:
        return "Unable to process image"

    # Extract image features
    features = extract_features(image)

    if features is None:
        return "Feature extraction failed"

    # Load trained model
    model = load_model()

    if model is None:
        return "Trained model not found"

    # Predict image
    prediction = model.predict([features])[0]

    if prediction == 1:
        result = "Tampered Image"
    else:
        result = "Authentic Image"

    print("Detection Result:", result)

    return result
