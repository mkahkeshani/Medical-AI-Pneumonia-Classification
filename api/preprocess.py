# =====================================================
# Image Preprocessing
# =====================================================

import cv2
import numpy as np


def preprocess_image(contents):
    """
    Convert uploaded image bytes to model input.
    """

    # Convert bytes to NumPy array
    nparr = np.frombuffer(contents, np.uint8)

    # Decode image
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Resize image
    image = cv2.resize(image, (224, 224))

    # Add batch dimension
    image = np.expand_dims(image, axis=0)

    return image