from fastapi import FastAPI, UploadFile, File
from config import MODEL_PATH
from preprocess import preprocess_image
from predictor import predict_image

# =========================================
# Create FastAPI Application
# =========================================

app = FastAPI()


# =========================================
# Root Endpoint
# Run FastAPI Server
# uvicorn main:app --reload
# =========================================

@app.get('/')
def home():
    return{'message": "Medical AI API is running.'}

# =========================================
# About Endpoint
# =========================================

@app.get('/about')
def about():
    return{
        "project": "Medical AI Pneumonia Classification",
        "framework": "FastAPI"
    }
    
# =========================================
# Prediction Endpoint
#http://127.0.0.1:8000/docs
# API Endpoint:
# Upload image → Preprocess → Predict → Return JSON result
# =========================================
@app.post("/predict")
def predict(file: UploadFile = File(...)):
    
    contents = file.file.read()
    image = preprocess_image(contents)
    return predict_image(image)



@app.post("/predict-debug")
def predict_debug(file: UploadFile = File(...)):

    contents = file.file.read()

    image = preprocess_image(contents)

    return predict_image(image)