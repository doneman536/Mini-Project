# 🥦 Cauliflower Disease Detection using Deep Learning & Streamlit

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-ff69b4.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Early detection of cauliflower plant diseases using deep learning-based image classification techniques. This project utilizes CNNs trained on the **VegNet dataset** and provides an interactive **Streamlit web app** for real-time disease prediction.

---

## 📌 Table of Contents

- [🚀 Features](#-features)
- [📊 Dataset](#-dataset)
- [🧠 Models Used](#-models-used)
- [📈 Performance](#-performance)
- [📦 Installation](#-installation)
- [🌐 Run the Streamlit App](#-run-the-streamlit-app)
- [🛠 Project Structure](#-project-structure)
- [🔮 Future Plans](#-future-plans)
- [👥 Contributors](#-contributors)
- [📜 License](#-license)

---

## 🚀 Features

✅ Detects 4 cauliflower plant health statuses:
- Bacterial Spot Rot  
- Black Rot  
- Downy Mildew  
- No Disease (Healthy)

✅ High-accuracy deep learning models (EfficientNetB1 up to 99.90%)  
✅ Streamlit-powered web UI for real-time prediction  
✅ Visual insights with EDA, performance metrics, and confusion matrices  
✅ Dataset preprocessing using morphological operations and adaptive thresholding

---

## 📊 Dataset

📁 **VegNet Dataset** – 7360 annotated images of cauliflower leaf conditions:  
- Download here: [https://data.mendeley.com/datasets/t5sssfgn2v/3](https://data.mendeley.com/datasets/t5sssfgn2v/3)

Dataset collected from Manikganj region (Bangladesh), classified into:
- Bacterial Spot Rot: 1730 images  
- Black Rot: 1800 images  
- Downy Mildew: 2060 images  
- No Disease: 1770 images  

---

## 🧠 Models Used

- 🔹 EfficientNet B0 – B4  
- 🔹 MobileNetV2  
- 🔹 DenseNet201  
- 🔹 ResNet152V2  
- 🔹 InceptionResNetV2  
- 🔹 Xception  

🧪 Best performing model: **EfficientNetB1** – 99.90% accuracy

---

## 📈 Performance

| Model           | Accuracy | Precision | Recall | F1-Score |
|----------------|----------|-----------|--------|----------|
| EfficientNetB1 | **99.90%** | 0.998     | 0.998  | 0.998    |
| DenseNet201     | 99.76%   | 0.997     | 0.996  | 0.997    |
| MobileNetV2     | 97.00%   | 0.97      | 0.96   | 0.96     |
| ResNet152V2     | 92.00%   | 0.93      | 0.91   | 0.92     |

---

## 📦 Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/yourusername/cauliflower-disease-detection.git
cd cauliflower-disease-detection
pip install -r requirements.txt



![alt text](<Screenshot 2025-07-08 at 11.02.53 AM.png>) 
![alt text](<Screenshot 2025-07-08 at 11.03.39 AM.png>) 
![alt text](<Screenshot 2025-07-08 at 11.04.13 AM.png>) 
![alt text](<Screenshot 2025-07-08 at 11.05.51 AM.png>) 
![alt text](<Screenshot 2025-07-08 at 11.10.07 AM.png>)