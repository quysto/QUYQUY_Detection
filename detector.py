"""
Lớp ObjectDetector - Xử lý phát hiện vật thể
"""

import cv2
import os
from ultralytics import YOLO
from pathlib import Path
import config

class ObjectDetector:
    def __init__(self, model_name=config.MODEL_NAME):
        """Khởi tạo detector với YOLO model"""
        print(f"📦 Loading YOLO model: {model_name}")
        self.model = YOLO(model_name)
        self.conf_threshold = config.CONFIDENCE_THRESHOLD
        self.iou_threshold = config.IOU_THRESHOLD
        
    def detect_image(self, image_path):
        """
        Phát hiện vật thể trong ảnh
        Args:
            image_path: đường dẫn file ảnh
        Returns:
            frame: ảnh có vẽ bounding box
            results: kết quả phát hiện
        """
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
        
        # Vẽ kết quả lên ảnh
        frame = self._draw_boxes(frame, results[0])
        
        return frame, results[0]
    
    def detect_video(self, video_path, output_path=None):
        """
        Phát hiện vật thể trong video
        Args:
            video_path: đường dẫn file video
            output_path: đường dẫn lưu video kết quả (tùy chọn)
        Returns:
            video file hoặc generator frame
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"❌ File không tìm thấy: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError(f"❌ Không thể mở video: {video_path}")
        
        # Lấy thông tin video
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"📹 Video info: {width}x{height}, {fps} FPS, {total_frames} frames")
        
        # Setup video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        if output_path:
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Phát hiện vật thể
            results = self.model(
                frame,
                conf=self.conf_threshold,
                iou=self.iou_threshold,
                verbose=False
            )
            
            # Vẽ kết quả
            frame = self._draw_boxes(frame, results[0])
            
            # Thêm thông tin frame
            text = f"Frame: {frame_count}/{total_frames}"
            cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                       config.FONT_SCALE, (255, 255, 255), 2)
            
            # Lưu frame
            if output_path:
                out.write(frame)
            
            # Hiển thị
            if config.SHOW_RESULTS:
                cv2.imshow('Object Detection', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            print(f"  ✓ Frame {frame_count}/{total_frames} xử lý xong")
        
        cap.release()
        if output_path:
            out.release()
        cv2.destroyAllWindows()
        
        print(f"✅ Hoàn thành! Video được lưu tại: {output_path}")
    
    def _draw_boxes(self, frame, results):
        """Vẽ bounding boxes lên frame"""
        # Lấy boxes từ results
        boxes = results.boxes
        
        for box in boxes:
            # Tọa độ
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Confidence và class
            conf = box.conf[0]
            cls = int(box.cls[0])
            class_name = results.names[cls]
            
            # Vẽ rectangle
            cv2.rectangle(frame, (x1, y1), (x2, y2), config.COLOR_BOX, config.BOX_THICKNESS)
            
            # Vẽ label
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
    
    def detect_and_count(self, image_path):
        """
        Phát hiện vật thể và đếm số lượng từng loại
        Returns:
            frame, dict chứa số lượng từng loại vật thể
        """
        frame, results = self.detect_image(image_path)
        
        # Đếm vật thể
        class_counts = {}
        for box in results.boxes:
            cls = int(box.cls[0])
            class_name = results.names[cls]
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
        
        return frame, class_counts
