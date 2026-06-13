# Object Detection API

Nếu bạn muốn dùng project như một package:

```bash
pip install -e .
```

## Usage

```python
from object_detection.detector import ObjectDetector
import cv2

# Khởi tạo
detector = ObjectDetector(model='yolov8n.pt')

# Phát hiện trong ảnh
frame, results = detector.detect_image('image.jpg')

# Phát hiện và đếm
frame, counts = detector.detect_and_count('image.jpg')
print(counts)  # {'person': 2, 'car': 1, ...}

# Phát hiện video
detector.detect_video('video.mp4', 'output.mp4')
```

## API Reference

### ObjectDetector

#### `__init__(model_name='yolov8n.pt')`
Khởi tạo detector với YOLO model.

**Parameters:**
- `model_name` (str): Tên model YOLO (yolov8n, yolov8s, ...)

#### `detect_image(image_path) -> (frame, results)`
Phát hiện vật thể trong ảnh.

**Parameters:**
- `image_path` (str): Đường dẫn file ảnh

**Returns:**
- `frame` (ndarray): Ảnh đã vẽ bounding boxes
- `results`: Kết quả YOLO

#### `detect_and_count(image_path) -> (frame, dict)`
Phát hiện và đếm vật thể.

**Returns:**
- `frame` (ndarray): Ảnh kết quả
- `dict`: Số lượng từng loại vật thể

#### `detect_video(video_path, output_path=None)`
Phát hiện vật thể trong video.

**Parameters:**
- `video_path` (str): Đường dẫn video
- `output_path` (str): Đường dẫn lưu kết quả

---

See [HUONG_DAN_CHITIET.md](HUONG_DAN_CHITIET.md) for more examples.
