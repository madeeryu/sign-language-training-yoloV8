from ultralytics import YOLO
import torch, gc

torch.cuda.empty_cache()
gc.collect()

if __name__ == "__main__":
    # 1. Load pre-trained COCO (agar konvergen lebih cepat)
    model = YOLO("yolov8n.pt")   # nano = paling cepat; ganti s/m/l/x sesuai GPU

    # 2. Trai
    model.train(
        data="data.yaml",
        epochs=100,
        imgsz=640,
        batch=8,          # turunkan kalau OOM
        name="sibi_letter",
        patience=15,
        augment=True,
        pretrained=True,
        device=0       # <–– ganti ini
    )

    # 3. Validasi otomatis setelah training selesai
    metrics = model.val()
    print("mAP@0.5 =", metrics.box.map50)