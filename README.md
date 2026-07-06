# 🩺 Medical AI Pneumonia Detection

A Deep Learning web application for detecting **Pneumonia** from Chest X-Ray images using **TensorFlow**, **FastAPI**, and **Streamlit**.

---

## 📌 Project Overview

This project uses an EfficientNet-B0 Convolutional Neural Network to classify Chest X-Ray images into two categories:

* ✅ NORMAL
* ❌ PNEUMONIA

The trained model is served through a FastAPI backend and accessed via a Streamlit web interface.

---

## 🚀 Features

* Chest X-Ray image upload
* AI-powered Pneumonia detection
* Confidence score
* Probability visualization
* FastAPI REST API
* Streamlit user interface
* TensorFlow EfficientNet-B0 model

---

## 🧠 Deep Learning Model

Model Architecture:

* EfficientNet-B0
* Transfer Learning
* Fine Tuning

Loss Function:

* Binary Cross Entropy

Optimizer:

* Adam

Output Activation:

* Sigmoid

---

## 📊 Performance

Final Accuracy:

**97%**

Classes:

* NORMAL
* PNEUMONIA

---

## 🏗 Project Structure

```text
Medical-AI-Pneumonia-Classification/

│

├── api/

├── frontend/

├── models/

├── dataset/

├── requirements.txt

├── README.md

└── .gitignore
```

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Medical-AI-Pneumonia-Classification.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Run FastAPI

```bash
cd api

uvicorn main:app --reload
```

---

## ▶ Run Streamlit

```bash
streamlit run frontend/app.py
```

---

## 🖼 Application

The application allows the user to:

1. Upload a Chest X-Ray image.
2. Send the image to the FastAPI backend.
3. Run TensorFlow inference.
4. Display:

   * Prediction
   * Confidence
   * Class probabilities

---

## 🛠 Technologies

* Python
* TensorFlow
* Keras
* FastAPI
* Streamlit
* OpenCV
* NumPy
* Pillow

---

## 📄 License

This project is intended for educational and research purposes only.
