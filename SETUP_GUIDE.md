# 🚀 Hướng dẫn chạy dự án Object Detection

## 📌 Tình trạng hiện tại

✅ Cài đặt thành công: `ultralytics`, `opencv-python`, `numpy`, `pillow`
❌ Vấn đề: PyTorch có lỗi DLL trên Windows (Microsoft Store Python)

## 🔧 Cách khắc phục (Chọn 1 trong 3)

### **Option 1: Cài Miniconda (✨ Khuyên dùng nhất)**

Miniconda là package manager của Conda, giúp install Python + tất cả dependencies dễ dàng.

**Bước 1:** Tải Miniconda
- Vào: https://docs.conda.io/projects/miniconda/en/latest/
- Download: **Miniconda3 Windows 64-bit**

**Bước 2:** Cài đặt
- Chạy file `.exe` vừa tải
- Chọn "Add Miniconda to PATH"
- Khởi động lại terminal

**Bước 3:** Tạo environment và chạy
```bash
conda create -n yolo python=3.11
conda activate yolo
cd d:\vckkk\object_detection
pip install -r requirements.txt
python quick_test.py
```

### **Option 2: Fix PyTorch hiện tại**

```bash
pip uninstall torch torchvision torchaudio -y
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

Sau đó chạy:
```bash
cd d:\vckkk\object_detection
python quick_test.py
```

### **Option 3: Dùng OpenCV (Không cần PyTorch)**

```bash
cd d:\vckkk\object_detection
python detect_opencv.py
```

**Lưu ý:** Phiên bản này sẽ tự động download trọng số YOLO (235MB)

---

## 📁 File scripts sẵn có

| Script | Mô tả | Yêu cầu |
|--------|------|--------|
| `quick_test.py` | Test nhanh | PyTorch |
| `detect_image.py` | Phát hiện ảnh | PyTorch |
| `detect_video.py` | Phát hiện video | PyTorch |
| `demo_test.py` | Demo tải ảnh | PyTorch |
| `demo_webcam.py` | Webcam real-time | PyTorch |
| `detect_opencv.py` | OpenCV version | OpenCV (có sẵn) |

---

## 🎯 Các bước tiếp theo

### Sau khi fix được PyTorch:

1. **Test phát hiện ảnh:**
```bash
python detect_image.py ./data/sample.jpg
```

2. **Test webcam:**
```bash
python demo_webcam.py
```

3. **Phát hiện video:**
```bash
python detect_video.py ./data/sample.mp4
```

---

## 💻 Lệnh hữu ích

```bash
# Kiểm tra Python version
python --version

# Kiểm tra PyTorch
python -c "import torch; print(torch.__version__)"

# Kiểm tra OpenCV
python -c "import cv2; print(cv2.__version__)"

# Kiểm tra ultralytics
python -c "from ultralytics import YOLO; print('OK')"
```

---

## 🎓 Học thêm về YOLO

- **YOLOv8 Docs:** https://docs.ultralytics.com/
- **YOLOv8 Models:** https://github.com/ultralytics/ultralytics
- **COCO Dataset:** https://cocodataset.org/ (80+ object classes)

---

## 📞 Nếu gặp sự cố

1. Kiểm tra file `requirements.txt` đã cài đủ chưa
2. Thử khởi động lại terminal
3. Xóa folder `.ultralytics_cache` nếu có lỗi download model
4. Thử phiên bản CPU của PyTorch

---

**Happy coding! 🚀**
