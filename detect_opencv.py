"""
Phiên bản simpified - Chỉ dùng OpenCV + YOLO weights (không cần PyTorch)
"""

import cv2
import numpy as np
import os
from pathlib import Path

class SimpleYOLODetector:
    """YOLO detector using OpenCV's DNN module"""
    
    def __init__(self):
        """Khởi tạo detector"""
        self.download_weights()
        
        # Load YOLO
        print("📦 Đang tải YOLO model...")
        self.net = cv2.dnn.readNet(
            "yolo/yolov3.weights",
            "yolo/yolov3.cfg"
        )
        
        with open("yolo/coco.names", "r") as f:
            self.classes = [line.strip() for line in f.readlines()]
        
        self.layer_names = self.net.getLayerNames()
        self.output_layers = [self.layer_names[i - 1] for i in self.net.getUnconnectedOutLayers()]
        
        print("✅ Model loaded successfully!")
    
    def download_weights(self):
        """Download YOLO weights if not exist"""
        os.makedirs("yolo", exist_ok=True)
        
        urls = {
            "yolo/yolov3.cfg": "https://raw.githubusercontent.com/pjreddie/darknet/master/cfg/yolov3.cfg",
            "yolo/coco.names": "https://raw.githubusercontent.com/pjreddie/darknet/master/data/coco.names",
            "yolo/yolov3.weights": "https://pjreddie.com/media/files/yolov3.weights"
        }
        
        import urllib.request
        for file_path, url in urls.items():
            if not os.path.exists(file_path):
                try:
                    print(f"⏳ Downloading {file_path}...")
                    urllib.request.urlretrieve(url, file_path)
                    print(f"✅ Downloaded {file_path}")
                except Exception as e:
                    print(f"⚠️  Could not download {file_path}: {e}")
    
    def detect_image(self, image_path):
        """Phát hiện vật thể trong ảnh"""
        img = cv2.imread(image_path)
        height, width, channels = img.shape
        
        # Prepare blob
        blob = cv2.dnn.blobFromImage(img, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
        self.net.setInput(blob)
        
        # Get outputs
        outs = self.net.forward(self.output_layers)
        
        # Process detections
        class_ids = []
        confidences = []
        boxes = []
        
        for out in outs:
            for detection in out:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]
                
                if confidence > 0.5:
                    # Get box coordinates
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)
                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)
                    
                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)
        
        # Apply NMS
        indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
        
        # Draw boxes
        for i in range(len(boxes)):
            if i in indexes:
                x, y, w, h = boxes[i]
                label = str(self.classes[class_ids[i]])
                confidence = confidences[i]
                
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(img, f"{label} {confidence:.2f}", (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        return img, class_ids, confidences

def main():
    print("🎯 YOLO Object Detection (OpenCV Version)\n")
    
    try:
        detector = SimpleYOLODetector()
        
        # Test image
        test_image = "data/test_objects.jpg"
        if os.path.exists(test_image):
            img, class_ids, confidences = detector.detect_image(test_image)
            
            os.makedirs("output", exist_ok=True)
            cv2.imwrite("output/result_opencv.jpg", img)
            print(f"✅ Result saved to output/result_opencv.jpg")
            
            cv2.imshow("Detection", img)
            cv2.waitKey(5000)
            cv2.destroyAllWindows()
        else:
            print(f"❌ Test image not found: {test_image}")
    
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
