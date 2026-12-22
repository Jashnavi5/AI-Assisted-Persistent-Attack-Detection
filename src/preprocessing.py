import os
import cv2

def load_image(image_path):
    if not os.path.exists(image_path):
        print("Image not found:", image_path)
        return None

    image = cv2.imread(image_path)

    if image is None:
        print("Unable to read image")
        return None

    return image


def resize_image(image, size=(256, 256)):
    return cv2.resize(image, size)


def preprocess_image(image_path):
    image = load_image(image_path)

    if image is None:
        return None

    image = resize_image(image)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    return image
