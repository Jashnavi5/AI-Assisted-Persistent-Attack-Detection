import cv2
import numpy as np

def extract_features(image):

    if image is None:
        return None

    features = []

    # Colour features
    mean_color = np.mean(image, axis=(0, 1))
    std_color = np.std(image, axis=(0, 1))

    features.extend(mean_color)
    features.extend(std_color)

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    # Brightness feature
    brightness = np.mean(gray)
    features.append(brightness)

    # Texture feature
    texture = np.std(gray)
    features.append(texture)

    # Edge detection
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.mean(edges > 0)
    features.append(edge_density)

    return np.array(features)
