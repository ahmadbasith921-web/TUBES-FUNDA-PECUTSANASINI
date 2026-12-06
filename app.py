import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
from ultralytics import YOLO
from resistor_calc import detect_resistor_bands

st.set_page_config(page_title="PecutSanaSini", layout="wide")
st.title("PecutSanaSini — Deteksi warna Resistor")

@st.cache_resource
def load_model():
    return YOLO("models/best.pt")

try:
    model = load_model()
except Exception as e:
    st.error(f"Model 'models/best.pt' belum ditemukan. Pastikan file hasil training sudah ditaruh di folder models/. Detail: {e}")
    st.stop()

st.sidebar.header("Pengaturan Deteksi")
conf_threshold = st.sidebar.slider("Confidence Threshold(Presentase di deteksi)", 0.10, 1.00, 0.60, 0.05)
input_mode = st.sidebar.radio("Sumber Gambar", ["Upload Foto", "Kamera / Webcam"])

uploaded_img = None
if input_mode == "Upload Foto":
    file = st.file_uploader("Unggah gambar komponen (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if file:
        uploaded_img = Image.open(file).convert("RGB")
else:
    cam = st.camera_input("Ambil foto komponen")
    if cam:
        uploaded_img = Image.open(cam).convert("RGB")

if uploaded_img is not None:
    img_np = np.array(uploaded_img)
    results = model.predict(img_np, conf=conf_threshold, iou=0.45, agnostic_nms=True)[0]

    col1, col2 = st.columns([3, 2])
    with col1:
        st.subheader("Hasil Deteksi")
        plotted_img = results.plot()
        st.image(plotted_img, use_container_width=True)

    with col2:
        st.subheader("Rekapitulasi Komponen")
        boxes = results.boxes
        if len(boxes) == 0:
            st.warning("Tidak ada komponen elektronika yang terdeteksi.")
        else:
            counts = {}
            resistor_results = []

            for idx, box in enumerate(boxes):
                cls_id = int(box.cls[0])
                label = model.names[cls_id]
                counts[label] = counts.get(label, 0) + 1

                if "resistor" in label.lower():
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    crop_rgb = img_np[y1:y2, x1:x2]
                    crop_bgr = crop_rgb[:, :, ::-1]
                    calc = detect_resistor_bands(crop_bgr)
                    resistor_results.append({
                        "Resistor #": len(resistor_results) + 1,
                        "Gelang Terbaca": " - ".join(calc["bands"]) if calc["bands"] else "-",
                        "Estimasi Nilai": calc["value"]
                    })

            df_bom = pd.DataFrame(list(counts.items()), columns=["Komponen", "Jumlah"])
            st.dataframe(df_bom, use_container_width=True, hide_index=True)

            if resistor_results:
                st.subheader("Pembacaan Nilai Resistor")
                st.dataframe(pd.DataFrame(resistor_results), use_container_width=True, hide_index=True)
