import streamlit as st
import tensorflow as tf
import numpy as np
import cv2
from PIL import Image
import os

# Configuration
MODEL_DIR = 'test_models'  # Folder where your 10 .keras models live
CLASS_NAMES = ['Bacterial spot rot', 'Black Rot', 'Disease Free', 'Downy Mildew']
IMAGE_SIZE = (224, 224)

st.title("Cauliflower Disease Detection")

# 1) Model selector
model_files = sorted([f for f in os.listdir(MODEL_DIR) if f.endswith('.keras') or f.endswith('.h5')])
selected_model = st.selectbox("Select a model:", model_files)

if selected_model:
    model_path = os.path.join(MODEL_DIR, selected_model)

    @st.cache_resource
    def load_model(path):
        return tf.keras.models.load_model(path)

    model = load_model(model_path)
    st.success(f"Loaded model: {selected_model}")

# 2) Image uploader
uploaded = st.file_uploader("Upload cauliflower leaf image", type=["jpg","jpeg","png"])
if uploaded and selected_model:
    # show original
    img_pil = Image.open(uploaded).convert("RGB")
    st.image(img_pil, caption="Original Image", use_container_width=True)

    # to OpenCV BGR
    img_np = np.array(img_pil)
    img_bgr = cv2.cvtColor(img_np, cv2.COLOR_RGB2BGR)

    # your preprocessing pipeline
    resized = cv2.resize(img_bgr, IMAGE_SIZE)
    kernel = np.ones((1,1), np.uint8)
    dilated = cv2.dilate(resized, kernel, iterations=1)
    eroded  = cv2.erode(dilated, kernel, iterations=1)
    blurred = cv2.GaussianBlur(eroded, (1,1), 0)

    # normalize
    proc = blurred.astype(np.float32) / 255.0
    inp  = np.expand_dims(proc, axis=0)

    # for display: convert back to uint8 RGB
    disp = (proc * 255).astype(np.uint8)
    disp = cv2.cvtColor(disp, cv2.COLOR_BGR2RGB)
    st.image(disp, caption="Preprocessed Image", use_container_width=True)

    if st.button("Predict"):
        preds = model.predict(inp)
        idx   = np.argmax(preds[0])
        cls   = CLASS_NAMES[idx]
        conf  = preds[0][idx] * 100
        st.subheader("Prediction")
        st.write(f"**{cls}** — {conf:.2f}% confidence")
