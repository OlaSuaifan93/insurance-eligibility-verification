
import cv2
import pytesseract
import numpy as np


def preprocess_image(image_path: str) -> np.ndarray:
    """
    Load and preprocess an insurance card image
    to improve OCR accuracy.
    """

    image = cv2.imread(image_path) # Load the image

    if image is None:
        raise ValueError(f"Could not load image: {image_path}")

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Reduce image noise
    denoised = cv2.GaussianBlur(gray, (3, 3), 0)

    # Convert to black and white
    processed = cv2.threshold(
        denoised,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return processed


def extract_text(image_path: str) -> str:
    """
    Extract text from an insurance card image using Tesseract.
    """

    processed_image = preprocess_image(image_path)

    extracted_text = pytesseract.image_to_string(
        processed_image,
        config="--psm 11"  # Sparse text with OSD (Orientation and Script Detection)
    )

    return extracted_text.strip()

'''
OCR only recognizes text. It does not yet understand
 which number is the member ID or which name belongs
to the subscriber. That will be our next
 module: parser.py
'''


def extract_text_with_positions(image_path: str) -> list:
    """
    Extract recognized words and their bounding-box coordinates.
    """

    processed_image = preprocess_image(image_path)

    results = pytesseract.image_to_data(
        processed_image,
        config="--psm 11",
        output_type=pytesseract.Output.DICT
    )

    extracted_words = []

    for i, word in enumerate(results["text"]):
        word = word.strip()

        if not word:
            continue

        try:
            confidence = float(results["conf"][i])
        except ValueError:
            continue

        if confidence < 0:
            continue

        extracted_words.append({
            "text": word,
            "x": results["left"][i],
            "y": results["top"][i],
            "width": results["width"][i],
            "height": results["height"][i],
            "confidence": confidence
        })

    return extracted_words
