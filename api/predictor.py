# =====================================================
# AI Predictor
# =====================================================

import tensorflow as tf

from config import MODEL_PATH

# -----------------------------------------------------
# Load model only once
# -----------------------------------------------------
model = tf.keras.models.load_model(MODEL_PATH)


# =====================================================
# AI Predictor
# =====================================================

import tensorflow as tf

from config import MODEL_PATH

# -----------------------------------------------------
# Load model once
# -----------------------------------------------------

model = tf.keras.models.load_model(MODEL_PATH)


def predict_image(image):

    prediction = model.predict(image, verbose=0)

    pneumonia_probability = float(prediction[0][0])

    normal_probability = 1 - pneumonia_probability

    if pneumonia_probability >= 0.5:

        result = "PNEUMONIA"

        confidence = pneumonia_probability

    else:

        result = "NORMAL"

        confidence = normal_probability

    return {

        "prediction": result,

        "confidence": round(confidence * 100, 2),

        "normal_probability": round(normal_probability * 100, 2),

        "pneumonia_probability": round(pneumonia_probability * 100, 2)

    }
    
    
    