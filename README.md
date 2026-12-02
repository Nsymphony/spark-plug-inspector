# ⚙️ Automotive Spark Plug AI Quality Inspector

[![Live Streamlit Demo](https://streamlit.io)](https://streamlit.app)

An automated computer vision prototype designed for **high-speed, non-contact visual quality inspection** on automotive component assembly lines. Built to detect surface fouling, electrode wear, insulator fractures, and structural anomalies in real time.

👉 **[Launch Live Interactive Demo](https://streamlit.app)**

---

## 🎯 Business Problem & Manufacturing ROI

Manual visual inspection of precision automotive components (such as spark plugs) faces three structural bottlenecks on high-throughput lines:
1. **Inspector Fatigue:** Human visual accuracy drops significantly over 8-hour shifts due to repetitive eye strain.
2. **Customer Escape Risk:** Even a small defect escape rate compromises zero-PPM OEM quality targets and IATF 16949 audit compliance.
3. **Lack of Digital Traceability:** Manual checks rarely capture time-stamped image logs for root-cause analysis.

### Value Delivered by Automated Vision AI
* **24/7 Consistent Inspection:** Eliminates shift-to-shift variability with sub-second inference per part.
* **Zero Line Disruption (Offline-First Pilot):** Designed to validate accuracy on reject-bin samples before integrating with conveyor PLCs or pneumatic reject gates.
* **Audit-Ready Logging:** Creates a digital record of pass/reject confidence scores for continuous quality improvement.

---

## 🛠️ Technical Architecture & Workflow

This prototype uses **Transfer Learning** on a lightweight Convolutional Neural Network (CNN) optimized for low-latency edge or cloud deployment:

1. **Image Acquisition & Standardization:** Input images are automatically resized to `224 × 224` RGB tensors and normalized (`[-1, 1]` scale) using `Pillow` and `NumPy`.
2. **Feature Extraction & Classification (`Keras / TensorFlow`):** A fine-tuned CNN (`keras_model.h5`) evaluates structural edges, ceramic integrity, and electrode condition to output class probabilities.
3. **Operator Decision Interface (`Streamlit`):** Delivers an instant visual verdict (**`PASS`** or **`REJECT`**) alongside the model's confidence percentage.

### Repository Structure
```text
spark-plug-inspector/
├── app.py              # Streamlit web application & inference pipeline
├── keras_model.h5      # Trained Convolutional Neural Network weights
├── labels.txt          # Class mapping (0: Good Spark Plug, 1: Defective Spark Plug)
├── requirements.txt    # Python dependencies for reproducible cloud deployment
└── README.md           # Project overview, ROI, and architecture documentation
```

---

## 🚀 Proposed 4-Week Plant Pilot Roadmap

| Phase | Milestone | Production Impact |
| :--- | :--- | :--- |
| **Week 1** | Define defect taxonomy & capture 200+ baseline images from plant reject bins | **Zero** (Offline in QA Lab) |
| **Week 2** | Fine-tune CNN model & calibrate lighting/camera fixture | **Zero** (Offline in QA Lab) |
| **Week 3** | Blind validation test measuring False Reject Rate vs. Defect Escape Rate | **Zero** (Offline in QA Lab) |
| **Week 4** | Executive ROI review & go/no-go decision for inline PLC integration | Management Gate |

---

*Developed by **Arun** — Automotive Domain Specialist & AI Solutions Consultant.*

