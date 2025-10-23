# 🚀 Quick Setup Guide

## Deteksi Huruf Isyarat SIBI dengan YOLOv8

Proyek ini berisi kode dan dataset untuk melatih model YOLOv8 agar dapat mengenali huruf alfabet dari Bahasa Isyarat Sistem Isyarat Bahasa Indonesia (SIBI) secara real-time.

## 📁 Struktur Folder
```
sign-language-train/
│
├── data.yaml          → daftar kelas & path train/val (akan dibaca oleh YOLO)
├── train.py           → skrip training
├── eval_realtime.py   → inference real-time via webcam
├── requirements.txt   → daftar dependency Python
├── yolov8n.pt         → bobot pre-trained COCO (akan otomatis diunduh bila belum ada)
│
├── train/             → gambar + label txt untuk training
├── valid/             → gambar + label txt untuk validasi (monitor over-fitting)
├── test/              → gambar + label txt untuk uji independen (opsional, tidak wajib)
└── weight/            → hasil training (*.pt) akan tersimpan di sini

```

## Intalasi

1. **Buat virtual environment (opsional tapi disarankan)**:

```bash

#windows
python -m venv venv
venv\Scripts\activate

#macOS/Linux
python3 -m venv venv
source venv/bin/activate

```
2. **Install Dependencies:**:

```bash
pip install -r requirements.txt
```
3. **pastikan torch sudah mendeteksi GPU (jika tersedia):**:
```bash
#windows
python -c "import torch; print(torch.cuda.is_available())"

#macOS/Linux
python3 -c "import torch; print(torch.cuda.is_available())"
```
## Menjalan Training
```bash
#windows
python train.py
#macOS/Linux
python3 train.py
```
### Penjelasan train.py
File ini berfungsi untuk melatih model YOLOv8 menggunakan dataset yang dikonfigurasi di data.yaml.
```bash
model = YOLO("yolov8n.pt")
model.train(
    data="data.yaml",
    epochs=100,
    imgsz=640,
    batch=8,
    name="sibi_letter",
    patience=15,
    augment=True,
    pretrained=True,
    device=0
)
```
**data.yaml** → berisi lokasi folder train/valid/test dan daftar class.
**epochs** → jumlah iterasi training.
**imgsz** → ukuran input gambar.
**batch** → jumlah gambar per iterasi mini-batch.
**device=0** → gunakan GPU pertama; ubah ke 'cpu' jika tidak ada GPU.

### Penjelasan Dataset
| Folder   | Fungsi          | Deskripsi                                   |
| -------- | --------------- | ------------------------------------------- |
| `train/` | Training data   | Data utama untuk melatih model              |
| `valid/` | Validation data | Mengevaluasi performa model selama training |
| `test/`  | Testing data    | Mengevaluasi model akhir setelah training   |

Setiap gambar dalam dataset memiliki file label .txt dengan format:

```bash
<class_id> <x_center> <y_center> <width> <height>
```
### Hasil Training
Setelah proses training selesai, YOLOv8 akan membuat folder hasil di:
```bash
runs/detect/sibi_letter/
```
Isinya meliputi:

**weights/best.pt** → Model terbaik berdasarkan performa validasi.
**weights/last.pt** → Model terakhir di akhir training.
**results.png** → Grafik hasil training (loss & mAP).
**confusion_matrix.png** → Visualisasi akurasi antar kelas.
File yang ada pada directory tersebut file best.pt dapat di salin ke folder weight/ untuk digunakan dalam deteksi real-time.

## Menjalankan Deteksi Real-Time
```bash
#windows
python eval_realtime.py
#macOS/Linux
python3 eval_realtime.py
```

Pastikan:
- Webcam aktif (ubah cap = cv2.VideoCapture(1) ke 0 jika kamera utama).
- Path WEIGHTS di eval_realtime.py sudah diarahkan ke lokasi file .pt.

### Penjelasan eval_realtime.py
Script ini akan:
- Membuka webcam menggunakan cv2.VideoCapture()
- Melakukan inference YOLOv8 secara langsung di setiap frame
- Menampilkan hasil deteksi beserta label dan confidence
- Menampilkan FPS di layar
- Keluar dengan menekan tombol Q

## Referensi
- https://docs.opencv.org/
- https://pytorch.org/get-started/locally/
- https://docs.opencv.org/
