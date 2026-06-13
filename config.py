"""
Cấu hình cho dự án Object Detection
"""

# Model configuration
MODEL_NAME = 'yolov8n.pt'  # nano (nhanh, nhẹ), có thể thay: yolov8s, yolov8m, yolov8l, yolov8x
CONFIDENCE_THRESHOLD = 0.5  # Ngưỡng độ tin cậy (0-1)
IOU_THRESHOLD = 0.45  # IoU threshold

# Input/Output paths
DATA_DIR = './data'
OUTPUT_DIR = './output'
MODELS_DIR = './models'

# Processing settings
SAVE_RESULTS = True  # Lưu kết quả vào output
SHOW_RESULTS = True  # Hiển thị ảnh/video kết quả
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.bmp']
VIDEO_EXTENSIONS = ['.mp4', '.avi', '.mov', '.mkv']

# Display settings
FONT_SCALE = 0.7
FONT_THICKNESS = 2
BOX_THICKNESS = 2
COLOR_BOX = (0, 255, 0)  # RGB: xanh lá
COLOR_TEXT = (0, 255, 0)
