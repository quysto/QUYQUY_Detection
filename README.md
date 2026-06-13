# 🎯 Object Detection - Phát hiện vật thể

Dự án AI phát hiện vật thể trong ảnh/video sử dụng **YOLOv8** - một mô hình computer vision hiện đại.

## 📋 Yêu cầu

- Python 3.8+
- CUDA 11.8+ (tùy chọn, để sử dụng GPU)

## 🚀 Cài đặt

### ⚠️ Lỗi PyTorch trên Windows?

Nếu gặp lỗi `ImportError: DLL load failed while importing _C`, hãy chọn một trong các giải pháp:

**Giải pháp 1: Dùng Conda (👑 Nhất khuyên)**
```bash
# Tải Miniconda: https://docs.conda.io/projects/miniconda/en/latest/
conda create -n yolo python=3.11
conda activate yolo
cd d:\vckkk\object_detection
pip install -r requirements.txt
python quick_test.py
```

**Giải pháp 2: Cài PyTorch CPU từ official**
```bash
pip uninstall torch torchvision -y
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

**Giải pháp 3: Dùng phiên bản OpenCV (khỏi cần PyTorch)**
```bash
python detect_opencv.py
```

### Cài đặt bình thường

1. **Tạo virtual environment (khuyên nghị)**
```bash
python -m venv venv

# Trên Windows:
venv\Scripts\activate

# Trên Linux/Mac:
source venv/bin/activate
```

2. **Cài đặt thư viện**
```bash
pip install -r requirements.txt
```

**Lưu ý:** Lần đầu chạy, model YOLOv8 sẽ tự động download (~135MB)

## 📸 Phát hiện vật thể trong ảnh

### Cách 1: Command line
```bash
python detect_image.py ./data/sample.jpg
```

### Cách 2: Trong Python script
```python
from detector import ObjectDetector

# Khởi tạo
detector = ObjectDetector()

# Phát hiện và đếm vật thể
frame, class_counts = detector.detect_and_count('./data/sample.jpg')

# In kết quả
for cls, count in class_counts.items():
    print(f"{cls}: {count}")
```

## 🎬 Phát hiện vật thể trong video

```bash
python detect_video.py ./data/sample.mp4
# Hoặc chỉ định thư mục output:
python detect_video.py ./data/sample.mp4 ./output/result.mp4
```

## ⚙️ Cấu hình

Chỉnh sửa file `config.py`:

```python
# Chọn model (nano nhanh nhất, x là chính xác nhất)
MODEL_NAME = 'yolov8n.pt'  # yolov8s, yolov8m, yolov8l, yolov8x

# Ngưỡng độ tin cậy (0-1)
CONFIDENCE_THRESHOLD = 0.5

# Hiển thị kết quả
SHOW_RESULTS = True

# Lưu kết quả vào file
SAVE_RESULTS = True
```

## 📊 Các model YOLO

| Model | Tốc độ | Độ chính xác | Kích thước |
|-------|--------|------------|-----------|
| YOLOv8n (Nano) | ⚡⚡⚡ | ⭐⭐⭐ | 6.3M |
| YOLOv8s (Small) | ⚡⚡ | ⭐⭐⭐⭐ | 22.5M |
| YOLOv8m (Medium) | ⚡ | ⭐⭐⭐⭐ | 49.7M |
| YOLOv8l (Large) | 🐢 | ⭐⭐⭐⭐⭐ | 83.9M |
| YOLOv8x (Extra) | 🐢🐢 | ⭐⭐⭐⭐⭐ | 135.5M |

## 📂 Cấu trúc dự án

```
object_detection/
├── config.py              # ⚙️  Cấu hình chung
├── detector.py            # 🤖 Lớp ObjectDetector
├── detect_image.py        # 📸 Phát hiện trong ảnh
├── detect_video.py        # 🎬 Phát hiện trong video
├── requirements.txt       # 📦 Dependencies
├── data/                  # 📁 Thư mục input (ảnh/video)
├── output/                # 📁 Thư mục output (kết quả)
├── models/                # 📁 Thư mục lưu model
└── README.md              # 📖 Hướng dẫn
```

## 💡 Ví dụ sử dụng

### Phát hiện ảnh từ webcam

```python
import cv2
from detector import ObjectDetector

detector = ObjectDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Phát hiện
    results = detector.model(frame, conf=0.5, verbose=False)
    frame = detector._draw_boxes(frame, results[0])
    
    cv2.imshow('Webcam Detection', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Phát hiện với custom confidence

```python
from detector import ObjectDetector

detector = ObjectDetector()
detector.conf_threshold = 0.8  # Chỉ phát hiện vật thể có confidence >= 80%
frame, results = detector.detect_image('./data/sample.jpg')
```

## 🐛 Xử lý sự cố

**❌ ImportError: DLL load failed while importing _C (PyTorch)**
- Khởi động mới terminal
- Chạy: `pip install --upgrade torch --index-url https://download.pytorch.org/whl/cpu`
- Hoặc dùng Conda (khuyên dùng)

**❌ ImportError: No module named 'ultralytics'**
```bash
pip install -r requirements.txt
```

**❌ CUDA out of memory**
- Giảm resolution ảnh
- Dùng model nhỏ hơn (nano hoặc small)
- Dùng CPU: `detector.model(..., device='cpu')`

**❌ Video không mở được**
- Cài `ffmpeg`: https://ffmpeg.org
- Trên Windows: `choco install ffmpeg` (nếu có Chocolatey)

## 📚 Tài liệu tham khảo

- [YOLOv8 Docs](https://docs.ultralytics.com/)
- [OpenCV Docs](https://docs.opencv.org/)

## 📝 License

MIT License

---

**Happy coding! 🚀**
