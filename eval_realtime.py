"""
Real-time evaluation huruf isyarat SIBI
Hanya menggunakan OpenCV (cv2.VideoCapture)
Hanya untuk WEBCAM (tidak untuk file video/rtsp)
"""
import cv2
import time
from ultralytics import YOLO

# ---------- konfigurasi ----------
WEIGHTS = "D:/PROJEK_7/Deteksi Isyarat Satu Tangan SIBI.v1i.yolov8/weight/best.pt"
IMGSZ   = 640
CONF    = 0.25
DEVICE  = ""          # kosong = auto (0 kalau CUDA ada, cpu kalau tidak)

# ---------- load model ----------
model = YOLO(WEIGHTS)
names = model.names

# ---------- buka kamera ----------
cap = cv2.VideoCapture(1)  # 0 = webcam default
if not cap.isOpened():
    raise RuntimeError("Gagal membuka webcam")

# ---------- loop ----------
print("[INFO] Tekan 'q' untuk keluar ...")
frame_id = 0
start = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        print("[WARN] Frame kosong")
        continue

    frame_id += 1

    # inferensi
    results = model.predict(frame, imgsz=IMGSZ, conf=CONF, device=DEVICE)
    result = results[0]
    annotated = result.plot()

    # hitung FPS
    elapsed = time.time() - start
    fps = frame_id / elapsed

    # info di gambar
    detect_text = ", ".join([f"{names[int(b.cls)]}:{float(b.conf):.2f}" for b in result.boxes])
    cv2.putText(annotated, f"FPS: {fps:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("SIBI Real-time (OpenCV)", annotated)

    # console log (opsional)
    print(f"[Frame {frame_id:04d}] FPS={fps:5.2f} | {detect_text}")

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ---------- selesai ----------
cap.release()
cv2.destroyAllWindows()
print("[INFO] Selesai.")