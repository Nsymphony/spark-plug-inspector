import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"

import streamlit as st
import tf_keras as keras
from PIL import Image, ImageOps
import numpy as np

st.set_page_config(page_title="Spark Plug AI Quality Inspector", page_icon="⚙️", layout="centered")

st.title("⚙️ Automotive Spark Plug AI Quality Inspector")
st.markdown("Automated visual inspection prototype for detecting **ceramic cracks, electrode wear, and fouling** on assembly lines.")

@st.cache_resource
def load_ai_model():
    model = keras.models.load_model("keras_model.h5", compile=False)
    with open("labels.txt", "r") as f:
        class_names = [line.strip() for line in f.readlines()]
    return model, class_names

model, class_names = load_ai_model()

uploaded_file = st.file_uploader("Upload a spark plug inspection image (JPG / PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Part Under Inspection", use_container_width=True)

    size = (224, 224)
    image_resized = ImageOps.fit(image, size, Image.Resampling.LANCZOS)
    image_array = np.asarray(image_resized)
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
    data[0] = normalized_image_array

    prediction = model.predict(data)
    index = np.argmax(prediction)
    confidence_score = prediction[0][index] * 100

    st.subheader("Inspection Verdict:")
    if index == 0:
        st.success(f"✅ **PASS — Good Spark Plug** (Confidence: {confidence_score:.1f}%)")
    else:
        st.error(f"🚨 **REJECT — Defective Spark Plug** (Confidence: {confidence_score:.1f}%)")
