<div align="center">

# 🤖 SIBI Sign Language Training with YOLOv8

### Train Your Own AI Model for Indonesian Sign Language Detection

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)](https://github.com/ultralytics/ultralytics)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

<img src="assets/training-banner.gif" alt="Training Process" width="80%">

[🚀 Quick Start](#-instalasi) · [📊 Dataset](#-penjelasan-dataset) · [🎯 Training](#-menjalankan-training) · [🔬 Testing](#-menjalankan-deteksi-real-time)

</div>

---

## 📸 Training Results Preview

<div align="center">

### 📈 Training Metrics
<img src="assets/results.png" alt="Training Results" width="90%">

### 🎯 Confusion Matrix & Validation

<table>
<tr>
<td width="25%"><img src="assets/confusion_matrix.png" alt="Confusion Matrix" width="100%"></td>
<td width="25%"><img src="assets/confusion_matrix_normalized.png" alt="Normalized Matrix" width="100%"></td>
<td width="25%"><img src="assets/BoxR_curve.png" alt="Recall Curve" width="100%"></td>
<td width="25%"><img src="assets/BoxPR_curve.png" alt="Recall Curve" width="100%"></td>
<td width="25%"><img src="assets/val_batch0_pred.jpg" alt="Validation Predictions" width="100%"></td>
</tr>
<tr>
<td align="center"><b>Confusion Matrix</b></td>
<td align="center"><b>Normalized Matrix</b></td>
<td align="center"><b>Recall Curve</b></td>
<td align="center"><b>Predictions Recall Curve</b></td>
<td align="center"><b>Val Predictions</b></td>
</tr>
</table>

### 🎥 Real-time Detection Demo
<img src="assets/realtime-demo.gif" alt="Real-time Detection" width="70%">

</div>

---

## 🎯 Tentang Proyek

Proyek ini menyediakan **end-to-end pipeline** untuk melatih model YOLOv8 dalam mengenali **huruf alfabet** dari Bahasa Isyarat **Sistem Isyarat Bahasa Indonesia (SIBI)** secara real-time.

### ✨ Fitur Utama

<table>
<tr>
<td width="50%">

#### 🎓 **Easy Training**
- Setup sederhana dengan pre-trained weights
- Custom dataset support
- Automatic data augmentation

#### 📊 **Comprehensive Metrics**
- Real-time training visualization
- Confusion matrix analysis
- mAP & Loss tracking

</td>
<td width="50%">

#### ⚡ **Real-time Inference**
- Webcam integration
- FPS counter
- Confidence score display

#### 🔧 **Flexible Configuration**
- Easy hyperparameter tuning
- Multiple model sizes
- GPU/CPU support

</td>
</tr>
</table>

---

## 📁 Struktur Folder

```
sign-language-train/
│
├── 📄 data.yaml          # Konfigurasi dataset & kelas
├── 🐍 train.py           # Script training utama
├── 🎥 eval_realtime.py   # Real-time inference via webcam
├── 📦 requirements.txt   # Python dependencies
├── 🤖 yolov8n.pt        # Pre-trained COCO weights (auto-download)
│
├── 📂 train/             # 🏋️ Training data
│   ├── images/          # Gambar training
│   └── labels/          # Label YOLO format (.txt)
│
├── 📂 valid/             # ✅ Validation data
│   ├── images/          # Gambar validasi
│   └── labels/          # Label validasi
│
├── 📂 test/              # 🧪 Testing data (optional)
│   ├── images/          # Gambar testing
│   └── labels/          # Label testing
│
├── 📂 weight/            # 💾 Trained models (.pt)
│   └── best.pt          # Best model checkpoint
│
├── 📂 runs/              # 📊 Training outputs
│   └── detect/          # Results & metrics
│       └── sibi_letter/ # Training artifacts
│
└── 📂 assets/            # 🖼️ Screenshots & demos
```

---

## 🛠️ Tech Stack

<div align="center">

| Deep Learning | Computer Vision | Tools | Visualization |
|---------------|----------------|-------|---------------|
| ![PyTorch](https://img.shields.io/badge/-PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) | ![OpenCV](https://img.shields.io/badge/-OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) | ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white) | ![Matplotlib](https://img.shields.io/badge/-Matplotlib-11557c?style=flat-square&logo=python&logoColor=white) |
| ![YOLOv8](https://img.shields.io/badge/-YOLOv8-00FFFF?style=flat-square&logo=yolo&logoColor=black) | ![NumPy](https://img.shields.io/badge/-NumPy-013243?style=flat-square&logo=numpy&logoColor=white) | ![Jupyter](https://img.shields.io/badge/-Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) | ![TensorBoard](https://img.shields.io/badge/-TensorBoard-FF6F00?style=flat-square&logo=tensorflow&logoColor=white) |
| ![Ultralytics](https://img.shields.io/badge/-Ultralytics-6F42C1?style=flat-square) | ![Pillow](https://img.shields.io/badge/-Pillow-3776AB?style=flat-square&logo=python&logoColor=white) | ![Git](https://img.shields.io/badge/-Git-F05032?style=flat-square&logo=git&logoColor=white) | ![Seaborn](https://img.shields.io/badge/-Seaborn-3776AB?style=flat-square) |

</div>

---

## 🚀 Instalasi

### 1️⃣ Clone Repository

```bash
git clone https://github.com/madeeryu/sign-language-training-yoloV8.git
cd sign-language-training-yoloV8
```

### 2️⃣ Buat Virtual Environment

<details open>
<summary><b>🪟 Windows</b></summary>

```bash
python -m venv venv
venv\Scripts\activate
```

</details>

<details>
<summary><b>🐧 Linux / 🍎 macOS</b></summary>

```bash
python3 -m venv venv
source venv/bin/activate
```

</details>

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Verifikasi GPU (Optional)

<details>
<summary><b>🔍 Cek CUDA Availability</b></summary>

**Windows:**
```bash
python -c "import torch; print('CUDA Available:', torch.cuda.is_available()); print('CUDA Version:', torch.version.cuda if torch.cuda.is_available() else 'N/A'); print('GPU Name:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A')"
```

**Linux/macOS:**
```bash
python3 -c "import torch; print('CUDA Available:', torch.cuda.is_available()); print('CUDA Version:', torch.version.cuda if torch.cuda.is_available() else 'N/A'); print('GPU Name:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A')"
```

> ✅ **Expected Output (with GPU):**
> ```
> CUDA Available: True
> CUDA Version: 11.8
> GPU Name: NVIDIA GeForce RTX 3060
> ```

> ⚠️ **Without GPU:**
> ```
> CUDA Available: False
> CUDA Version: N/A
> GPU Name: N/A
> ```

</details>

---

## 📊 Penjelasan Dataset

### 📁 Struktur Dataset

| Folder     | Tujuan              | Deskripsi                                      | Proporsi  |
|------------|---------------------|------------------------------------------------|-----------|
| 📂 `train/` | **Training Data**   | Data utama untuk melatih model                | ~70-80%   |
| 📂 `valid/` | **Validation Data** | Monitoring performa & mencegah overfitting    | ~15-20%   |
| 📂 `test/`  | **Testing Data**    | Evaluasi final model (optional)               | ~10-15%   |

### 🏷️ Format Label YOLO

Setiap gambar memiliki file `.txt` dengan format:

```
<class_id> <x_center> <y_center> <width> <height>
```

**Contoh `image001.txt`:**
```
0 0.516 0.432 0.234 0.456
```

| Parameter    | Range     | Deskripsi                        |
|--------------|-----------|----------------------------------|
| `class_id`   | 0 - (n-1) | ID kelas huruf (0=A, 1=B, dst)  |
| `x_center`   | 0.0 - 1.0 | Koordinat X tengah (normalized) |
| `y_center`   | 0.0 - 1.0 | Koordinat Y tengah (normalized) |
| `width`      | 0.0 - 1.0 | Lebar bounding box (normalized) |
| `height`     | 0.0 - 1.0 | Tinggi bounding box (normalized)|

### 📝 Konfigurasi data.yaml

```yaml
path: /path/to/dataset  # Root dataset path
train: train/images     # Training images
val: valid/images       # Validation images
test: test/images       # Testing images (optional)

# Kelas SIBI (26 huruf alfabet)
names:
  0: A
  1: B
  2: C
  # ... hingga Z
  25: Z
```

---

## 🎯 Menjalankan Training

### ▶️ Start Training

<details open>
<summary><b>🪟 Windows</b></summary>

```bash
python train.py
```

</details>

<details>
<summary><b>🐧 Linux / 🍎 macOS</b></summary>

```bash
python3 train.py
```

</details>

### ⚙️ Penjelasan train.py

```python
from ultralytics import YOLO

# Load pre-trained YOLOv8n model
model = YOLO("yolov8n.pt")

# Train the model
results = model.train(
    data="data.yaml",        # Path to dataset config
    epochs=100,              # Training iterations
    imgsz=640,              # Input image size
    batch=8,                # Batch size (adjust based on GPU)
    name="sibi_letter",     # Project name
    patience=15,            # Early stopping patience
    augment=True,           # Enable data augmentation
    pretrained=True,        # Use pre-trained weights
    device=0                # GPU device (0, 1, 2... or 'cpu')
)
```

### 🎚️ Hyperparameter Guide

| Parameter     | Default | Recommended | Deskripsi                           |
|--------------|---------|-------------|-------------------------------------|
| `epochs`     | 100     | 100-300     | Jumlah iterasi training            |
| `imgsz`      | 640     | 640         | Ukuran input (harus kelipatan 32)  |
| `batch`      | 8       | 8-32        | Sesuaikan dengan VRAM GPU          |
| `patience`   | 15      | 15-50       | Early stopping threshold           |
| `device`     | 0       | 0 or 'cpu'  | GPU ID atau CPU                    |

<details>
<summary><b>💡 Tips Optimasi</b></summary>

- **GPU 4GB**: batch=4, imgsz=416
- **GPU 6GB**: batch=8, imgsz=640
- **GPU 8GB+**: batch=16, imgsz=640
- **CPU Only**: batch=2, epochs=50

</details>

---

## 📈 Hasil Training

### 📂 Output Directory

Training akan menghasilkan folder di:

```
runs/detect/sibi_letter/
├── weights/
│   ├── best.pt           # ⭐ Model terbaik (berdasarkan validation mAP)
│   └── last.pt           # Model terakhir (epoch akhir)
├── results.png           # 📊 Grafik training metrics
├── confusion_matrix.png  # 🎯 Matrix akurasi antar kelas
├── F1_curve.png         # 📈 F1 score curve
├── PR_curve.png         # 📉 Precision-Recall curve
├── P_curve.png          # Precision curve
├── R_curve.png          # Recall curve
└── args.yaml            # ⚙️ Training configuration
```

### 📊 Memahami Metrics

<table>
<tr>
<td width="50%">

#### 📈 **Training Curves**
- **Loss**: Harus menurun seiring epochs
- **mAP50**: Mean Average Precision (IoU 0.5)
- **mAP50-95**: Rata-rata mAP untuk IoU 0.5-0.95
- **Precision**: True Positive / (TP + FP)
- **Recall**: True Positive / (TP + FN)

</td>
<td width="50%">

#### 🎯 **Confusion Matrix**
- Diagonal = Prediksi benar
- Off-diagonal = Kesalahan klasifikasi
- Cari pola huruf yang sering tertukar
- Gunakan untuk improve dataset

</td>
</tr>
</table>

### 💾 Menyimpan Best Model

```bash
# Copy best model ke folder weight/
cp runs/detect/sibi_letter/weights/best.pt weight/
```

---

## 🔬 Menjalankan Deteksi Real-Time

### ▶️ Start Real-time Detection

<details open>
<summary><b>🪟 Windows</b></summary>

```bash
python eval_realtime.py
```

</details>

<details>
<summary><b>🐧 Linux / 🍎 macOS</b></summary>

```bash
python3 eval_realtime.py
```

</details>

### ⚙️ Penjelasan eval_realtime.py

```python
import cv2
from ultralytics import YOLO

# Load trained model
WEIGHTS = "weight/best.pt"
model = YOLO(WEIGHTS)

# Open webcam
cap = cv2.VideoCapture(0)  # 0 = default camera, 1 = external camera

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Run inference
    results = model(frame)
    
    # Draw bounding boxes & labels
    annotated_frame = results[0].plot()
    
    # Display FPS
    cv2.imshow("SIBI Detection", annotated_frame)
    
    # Press 'Q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### 🎮 Kontrol Keyboard

| Key | Action              |
|-----|---------------------|
| `Q` | Quit application    |
| `S` | Save screenshot     |
| `R` | Reload model        |

### 🎥 Konfigurasi Kamera

```python
# Kamera internal laptop
cap = cv2.VideoCapture(0)

# Kamera eksternal
cap = cv2.VideoCapture(1)

# IP Camera / DroidCam
cap = cv2.VideoCapture("http://192.168.1.10:4747/video")
```

---

## 🐛 Troubleshooting

<details>
<summary><b>❌ CUDA Out of Memory</b></summary>

**Solusi:**
1. Kurangi `batch` size (8 → 4 → 2)
2. Kurangi `imgsz` (640 → 416)
3. Tutup aplikasi lain yang menggunakan GPU
4. Gunakan `device='cpu'` jika perlu

```python
# Low VRAM configuration
model.train(
    batch=2,
    imgsz=416,
    device='cpu'  # Use CPU instead
)
```

</details>

<details>
<summary><b>❌ Webcam Not Found</b></summary>

**Solusi:**
1. Cek apakah kamera terdeteksi:
```python
import cv2
cap = cv2.VideoCapture(0)
print("Kamera terbuka:", cap.isOpened())
```

2. Coba index berbeda (0, 1, 2)
3. Pastikan kamera tidak digunakan aplikasi lain
4. Update driver kamera

</details>

<details>
<summary><b>⚠️ Model Not Converging</b></summary>

**Kemungkinan Penyebab:**
- ❌ Dataset terlalu kecil (< 100 gambar/kelas)
- ❌ Label tidak akurat
- ❌ Learning rate terlalu tinggi
- ❌ Augmentasi terlalu agresif

**Solusi:**
1. Tambah data training
2. Verifikasi label dengan tools seperti LabelImg
3. Turunkan learning rate: `lr0=0.001`
4. Coba model lebih besar: `yolov8s.pt` atau `yolov8m.pt`

</details>

<details>
<summary><b>🐌 Training Too Slow</b></summary>

**Optimasi:**
1. ✅ Gunakan GPU (CUDA)
2. ✅ Tingkatkan batch size (jika VRAM cukup)
3. ✅ Gunakan mixed precision training:
```python
model.train(amp=True)
```
4. ✅ Gunakan model lebih kecil: `yolov8n.pt`

</details>

---

## 🎓 Tips & Best Practices

### 📸 Dataset Collection

<table>
<tr>
<td width="50%">

#### ✅ **DO's**
- Koleksi minimal 100-500 gambar per kelas
- Variasi pencahayaan (terang, redup, backlight)
- Variasi background (polos, kompleks)
- Variasi jarak kamera (dekat, sedang, jauh)
- Multiple hand positions & orientations
- Different skin tones & hand sizes

</td>
<td width="50%">

#### ❌ **DON'Ts**
- Jangan gunakan gambar blur/tidak fokus
- Hindari gambar terlalu gelap/terang
- Jangan duplikasi gambar yang sama
- Hindari bounding box terlalu ketat/longgar
- Jangan mix berbagai format label

</td>
</tr>
</table>

### 🎯 Training Strategy

1. **Start Small** → Train dengan dataset kecil dulu (50-100 images)
2. **Validate Early** → Cek hasil setiap 10-20 epochs
3. **Analyze Errors** → Pelajari confusion matrix
4. **Augment Wisely** → Tambah augmentasi bertahap
5. **Fine-tune** → Adjust hyperparameter berdasarkan hasil

### 📊 Model Selection

| Model     | Size    | Speed      | Accuracy | Use Case                |
|-----------|---------|------------|----------|-------------------------|
| YOLOv8n   | 3.2 MB  | ⚡⚡⚡       | ⭐⭐      | Mobile, Embedded       |
| YOLOv8s   | 11.2 MB | ⚡⚡        | ⭐⭐⭐     | Real-time detection    |
| YOLOv8m   | 25.9 MB | ⚡         | ⭐⭐⭐⭐    | Balanced               |
| YOLOv8l   | 43.7 MB | 🐌         | ⭐⭐⭐⭐⭐   | High accuracy required |

---

## 🚀 Advanced Usage

### 🔄 Resume Training

```python
# Resume from last checkpoint
model = YOLO("runs/detect/sibi_letter/weights/last.pt")
model.train(resume=True)
```

### 🎨 Custom Augmentation

```python
model.train(
    data="data.yaml",
    augment=True,
    hsv_h=0.015,      # Hue augmentation
    hsv_s=0.7,        # Saturation
    hsv_v=0.4,        # Value
    degrees=10.0,     # Rotation
    translate=0.1,    # Translation
    scale=0.5,        # Scaling
    fliplr=0.5,       # Horizontal flip
    mosaic=1.0        # Mosaic augmentation
)
```

### 📊 Export Model

```python
# Export to different formats
model = YOLO("weight/best.pt")

# ONNX (for deployment)
model.export(format="onnx")

# TensorFlow Lite (mobile)
model.export(format="tflite")

# CoreML (iOS)
model.export(format="coreml")
```

---

## 📚 Referensi & Resources

### 📖 Documentation

- [Ultralytics YOLOv8 Docs](https://docs.ultralytics.com/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)
- [OpenCV Documentation](https://docs.opencv.org/)
- [YOLO Paper (Original)](https://arxiv.org/abs/1506.02640)

### 🎓 Tutorials

- [YOLOv8 Training Tutorial](https://github.com/ultralytics/ultralytics)
- [Custom Dataset Training](https://docs.ultralytics.com/modes/train/)
- [Object Detection Best Practices](https://blog.roboflow.com/yolov8-guide/)

### 🛠️ Tools

- [LabelImg](https://github.com/heartexlabs/labelImg) - Image annotation tool
- [Roboflow](https://roboflow.com/) - Dataset management
- [CVAT](https://cvat.org/) - Computer vision annotation tool

---

## 🤝 Contributing

Kontribusi sangat diterima! Silakan ikuti langkah berikut:

1. 🍴 Fork repository ini
2. 🌿 Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push ke branch (`git push origin feature/AmazingFeature`)
5. 🎉 Buat Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 📧 Contact & Support

**Ahmad Al**

📧 Email: [ahmadal2404@gmail.com](mailto:ahmadal2404@gmail.com)

🔗 Project Link: [SIBI Sign Language Training](https://github.com/madeeryu/sign-language-training-yoloV8.git)

---

## Acknowledgments

- [Ultralytics](https://ultralytics.com/) for YOLOv8
- [PyTorch Team](https://pytorch.org/) for the framework
- [OpenCV Community](https://opencv.org/) for computer vision tools
- SIBI community for sign language resources

---

