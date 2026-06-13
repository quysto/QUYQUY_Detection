"""
Script demo phát hiện vật thể từ webcam
Nhấn 'q' để thoát
"""

import cv2
from detector import ObjectDetector
import config

def main():
    print("🎥 Chương trình phát hiện vật thể từ webcam")
    print("📌 Nhấn 'q' để thoát\n")
    
    # Khởi tạo detector
    detector = ObjectDetector()
    
    # Mở webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Không thể mở webcam!")
        return
    
    print("✅ Webcam đã mở")
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        
        # Phát hiện vật thể
        results = detector.model(
            frame,
            conf=config.CONFIDENCE_THRESHOLD,
            iou=config.IOU_THRESHOLD,
            verbose=False
        )
        
        # Vẽ kết quả
        frame = detector._draw_boxes(frame, results[0])
        
        # Thêm thông tin FPS
        text = f"Frame: {frame_count}"
        cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                   0.7, (255, 255, 255), 2)
        
        # Hiển thị
        cv2.imshow('Object Detection - Webcam', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n✋ Thoát chương trình...")
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print(f"✅ Xử lý xong {frame_count} frames")

if __name__ == "__main__":
    main()
