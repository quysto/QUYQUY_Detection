# 🎯 Object Detection Project - Hướng dẫn hoàn chỉnh

Dự án AI phát hiện vật thể trong ảnh/video sử dụng **YOLOv8** - mô hình phát hiện đối tượng SOTA.

## 📦 Cấu trúc dự án

```
object_detection/
├── app.py                      # 🌐 Web App (Streamlit)
├── gui_app.py                  # 🖥️  Desktop App (Tkinter) ⭐ Khuyên dùng
├── cli.py                      # 💻 Command-line Tool
├── detective.py                # 🤖 Core detection module
├── config.py                   # ⚙️  Cấu hình
├── quick_test.py              # 🚀 Test nhanh
├── simple_demo.py             # 📝 Demo đơn giản
├── data/                      # 📁 Thử ảnh/video input
├── output/                    # 📁 Kết quả output
├── requirements.txt           # 📦 Dependencies (PyTorch)
├── requirements_streamlit.txt # 📦 Dependencies (Streamlit web)
└── README.md                  # 📖 Hướng dẫn này
```

---

## 🚀 Cách sử dụng (3 phương pháp)

### **🥇 Phương pháp 1: Desktop App (Khuyên dùng nhất) ⭐**

Giao diện đẹp, không cần cài PyTorch phức tạp:

```bash
python gui_app.py
```

**Tính năng:**
- ✅ Tải ảnh dragg-drop
- ✅ Điều chỉnh confidence realtime
- ✅ Chọn model YOLO
- ✅ Hiển thị kết quả ngay
- ✅ Lưu ảnh kết quả

---

### **🥈 Phương pháp 2: Command-line Tool**

Cho người dùng kỹ thuật:

```bash
# Phát hiện ảnh
python cli.py detect image.jpg --confidence 0.5 --model yolov8n

# Phát hiện video
python cli.py detect video.mp4 --model yolov8s

# Xem trợ giúp
python cli.py --help
```

**Ví dụ:**
```bash
python cli.py detect ./data/test_objects.jpg
python cli.py detect sample.mp4 --model yolov8m --conf 0.7
```

---

### **🥉 Phương pháp 3: Web App (Streamlit)**

Nếu bạn có PyTorch cài đúng:

```bash
streamlit run app.py
```

Sau đó truy cập: `http://localhost:8501`

---

## 🛠️ Cài đặt

### **Bước 1: Clone/Download project**
```bash
cd d:\vckkk\object_detection
```

### **Bước 2: Cài PyTorch (Khuyên dùng Miniconda)**

**Option A: Cài Miniconda (Tốt nhất)**
```bash
# Tải: https://docs.conda.io/projects/miniconda/en/latest/
conda create -n yolo python=3.11
conda activate yolo
pip install -r requirements.txt
python gui_app.py
```

**Option B: Cài PyTorch CPU (Nếu có Python 3.11)**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
python gui_app.py
```

### **Bước 3: Chạy ứng dụng**

```bash
# Desktop GUI (Khuyên dùng)
python gui_app.py

# Hoặc CLI
python cli.py detect image.jpg

# Hoặc Web
streamlit run app.py
```

---

## 💡 Các loại vật thể có thể phát hiện

COCO Dataset - **80+ class**:

| Loại | Ví dụ |
|------|-------|
| **Người & động vật** | person, dog, cat, horse, cow, bird, sheep, bear, zebra, giraffe |
| **Xe cộ** | car, truck, bus, motorcycle, bicycle, airplane, boat, train |
| **Đồ vật hàng ngày** | bottle, cup, fork, knife, spoon, bowl, plate, glass, chair, table, bed, sofa, laptop, keyboard, mouse |
| **Ăn uống** | pizza, sandwich, hot dog, apple, orange, banana, carrot, donut, cake |
| **Thể thao** | ball, baseball bat, baseball glove, frisbee, skateboard, tennis racket, sports shoes |
| **Khác** | backpack, handbag, suitcase, umbrella, hat, shoes, tie, sunglasses |

---

## 📊 So sánh các Model YOLO

| Model | Tốc độ | Độ chính xác | Kích thước | Khuyên cho |
|-------|--------|-------------|-----------|-----------|
| **YOLOv8n** (Nano) | ⚡⚡⚡ | ⭐⭐⭐ | 6.3MB | CPU, WebCam real-time |
| **YOLOv8s** (Small) | ⚡⚡ | ⭐⭐⭐⭐ | 22.5MB | Cân bằng |
| **YOLOv8m** (Medium) | ⚡ | ⭐⭐⭐⭐⭐ | 49.7MB | Chính xác hơn |
| **YOLOv8l** (Large) | 🐢 | ⭐⭐⭐⭐⭐ | 83.9MB | Server mạnh |
| **YOLOv8x** (XL) | 🐢🐢 | ⭐⭐⭐⭐⭐ | 135.5MB | GPU mạnh |

---

## 🎓 Ví dụ sử dụng từng cách

### **1. Desktop GUI (Dễ nhất)**

```bash
python gui_app.py
```

Sau đó:
1. Bấm 📸 "Tải ảnh"
2. Chọn file ảnh
3. Điều chỉnh **Confidence** nếu cần
4. Bấm 🔍 "Phát hiện vật thể"
5. Xem kết quả
6. Bấm 💾 "Lưu kết quả"

### **2. CLI (Command-line)**

```bash
# Phát hiện ảnh
python cli.py detect ./data/test_objects.jpg

# Phát hiện với model khác
python cli.py detect image.jpg --model yolov8m --conf 0.6

# Phát hiện video
python cli.py detect video.mp4 --model yolov8s
```

### **3. Python Script (Lập trình)**

```python
from ultralytics import YOLO
import cv2

# Load model
model = YOLO('yolov8n.pt')

# Detect
image = cv2.imread('image.jpg')
results = model(image, conf=0.5)

# Get results
for box in results[0].boxes:
    conf = float(box.conf[0])
    cls = int(box.cls[0])
    class_name = results[0].names[cls]
    print(f"{class_name}: {conf:.2%}")

# Draw
result_image = results[0].plot()
cv2.imwrite('result.jpg', result_image)
```

---

## ⚙️ Cấu hình

Chỉnh sửa `config.py`:

```python
# Model
MODEL_NAME = 'yolov8n.pt'  # Chọn: yolov8n, yolov8s, yolov8m, ...

# Thresholds
CONFIDENCE_THRESHOLD = 0.5   # 0-1 (cao = chỉ phát hiện chắc chắn)
IOU_THRESHOLD = 0.45         # 0-1 (tránh duplicate detection)

# Output
SAVE_RESULTS = True
SHOW_RESULTS = True
```

---

## 🐛 Xử lý sự cố

### **❌ Lỗi: ImportError: DLL load failed (PyTorch)**

**Giải pháp:**
```bash
# 1. Dùng Miniconda (Tốt nhất)
conda create -n yolo python=3.11
conda activate yolo
pip install -r requirements.txt

# 2. Hoặc reinstall PyTorch CPU
pip uninstall torch torchvision -y
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### **❌ Ứng dụng chạy chậm**

- Giảm resolution ảnh
- Dùng model nhỏ hơn (nano)
- Tăng confidence threshold
- Dùng GPU nếu có

### **❌ GUI không hiển thị ảnh**

- Kiểm tra ảnh đúng format (jpg, png, bmp)
- Ảnh không corrupted
- Thử ảnh test: `./data/test_objects.jpg`

### **❌ Video xử lý quá lâu**

- Giảm độ dài video
- Dùng model nhỏ hơn
- Tăng confidence để filter prediction

---

## 📚 Tài liệu tham khảo

- **YOLOv8 Docs**: https://docs.ultralytics.com/
- **OpenCV Docs**: https://docs.opencv.org/
- **COCO Dataset**: https://cocodataset.org/
- **Tkinter Guide**: https://tkdocs.com/tutorial/index.html

---

## 🔐 Requirements

### PyTorch Version
```bash
pip install -r requirements.txt
```

Nội dung:
- ultralytics==8.0.147
- opencv-python==4.8.1.78
- torch==2.0.1
- torchvision==0.15.2
- numpy==1.24.3
- Pillow==10.0.0

### Streamlit Version
```bash
pip install -r requirements_streamlit.txt
```

---

## 🎯 Bài tập nâng cao

1. **Train model custom**
   - Thu thập dataset của riêng bạn
   - Train YOLO trên dataset
   - Deploy model custom

2. **Tích hợp vào ứng dụng khác**
   - REST API với Flask/FastAPI
   - Webhook notifications
   - Database lưu results

3. **Tối ưu performance**
   - Quantization (INT8)
   - ONNX export
   - TensorRT optimization
   - EdgeAI deployment

4. **Mobile deployment**
   - Convert sang CoreML (iOS)
   - Convert sang TFLite (Android)
   - React Native app

---

## 📊 Kết quả ví dụ

```
✅ Phát hiện thành công! Tìm thấy 15 vật thể:

📊 Thống kê:
  person: 3
  car: 2
  dog: 1
  cat: 2
  bicycle: 1
  backpack: 2
  ...
  Tổng: 15

💾 Kết quả lưu tại: output/result_image.jpg
```

---

## 🚀 Deploy online

### **Google Colab (Free GPU)**
```python
# Chạy trong Colab notebook
!git clone https://github.com/your-repo/object-detection.git
%cd object-detection
!pip install -r requirements.txt
!python cli.py detect image.jpg
```

### **Hugging Face Spaces**
- Deploy Streamlit app miễn phí
- Kết nối với GitHub
- Auto-update

### **AWS/GCP/Azure**
- Dùng containerization (Docker)
- Deploy trên VM/Serverless
- Scale theo traffic

---

## 📝 License

MIT License - Dùng tự do cho học tập & thương mại

---

## 💬 Hỗ trợ

Nếu gặp sự cố:
1. Kiểm tra requirements đã cài đầy đủ
2. Thử restart terminal
3. Kiểm tra file ảnh/video có hợp lệ
4. Xem error message cẩn thận

---

**Happy Object Detecting! 🎯✨**

Made with ❤️ using YOLOv8 & Python
