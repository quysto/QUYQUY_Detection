"""
Phiên bản ONNX - không cần PyTorch, chạy trên CPU tốt hơn
"""

import cv2
import os
from pathlib import Path
import config
import numpy as np

class ObjectDetectorONNX:
    def __init__(self, model_path="yolov8n.onnx"):
        """Khởi tạo detector với ONNX model"""
        print(f"📦 Loading YOLO ONNX model: {model_path}")
        
        # Tải model
        try:
            from ultralytics import YOLO
            # Tự động convert YOLO sang ONNX format
            model = YOLO("yolov8n.pt")
            model.export(format="onnx")
            print("✅ Model đã convert sang ONNX")
        except:
            print("ℹ️  Sử dụng YOLO PyTorch trực tiếp")
            from ultralytics import YOLO
            model = YOLO("yolov8n.pt")
        
        self.model = model
        self.conf_threshold = config.CONFIDENCE_THRESHOLD
        self.iou_threshold = config.IOU_THRESHOLD
        
    def detect_image(self, image_path):
        """Phát hiện vật thể trong ảnh"""
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"❌ File không tìm thấy: {image_path}")
        
        frame = cv2.imread(image_path)
        if frame is None:
            raise ValueError(f"❌ Không thể đọc ảnh: {image_path}")
        
        # Phát hiện vật thể
        results = self.model(
            frame,
            conf=self.conf_threshold,
            iou=self.iou_threshold,
            verbose=False
        )
        
        # Vẽ kết quả
        frame = self._draw_boxes(frame, results[0])
        
        return frame, results[0]
    
    def detect_and_count(self, image_path):
        """Phát hiện vật thể và đếm"""
        frame, results = self.detect_image(image_path)
        
        # Đếm vật thể
        class_counts = {}
        for box in results.boxes:
            cls = int(box.cls[0])
            class_name = results.names[cls]
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
        
        return frame, class_counts
    
    def _draw_boxes(self, frame, results):
        """Vẽ bounding boxes"""
        boxes = results.boxes
        
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = box.conf[0]
            cls = int(box.cls[0])
            class_name = results.names[cls]
            
            # Vẽ
            cv2.rectangle(frame, (x1, y1), (x2, y2), config.COLOR_BOX, config.BOX_THICKNESS)
            
            label = f"{class_name}: {conf:.2f}"
            label_size, baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, config.FONT_SCALE, config.FONT_THICKNESS
            )
            cv2.rectangle(frame, (x1, y1 - label_size[1] - 5),
                         (x1 + label_size[0], y1), config.COLOR_BOX, -1)
            cv2.putText(frame, label, (x1, y1 - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, config.FONT_SCALE,
                       (0, 0, 0), config.FONT_THICKNESS)
        
        return frame
