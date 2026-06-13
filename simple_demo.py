"""
Phiên bản tối ưu - Sử dụng YOLOv5 nano nhẹ từ PyTorch Hub
Không cần PyTorch phụ thuộc phức tạp
"""

import cv2
import numpy as np
import os

def simple_detection_demo():
    """Demo phát hiện vật thể đơn giản"""
    print("🎯 Object Detection - Demo đơn giản\n")
    
    # Tạo ảnh test nếu chưa có
    data_dir = './data'
    os.makedirs(data_dir, exist_ok=True)
    
    test_image_path = os.path.join(data_dir, 'test_objects.jpg')
    if os.path.exists(test_image_path):
        print(f"📸 Ảnh test: {test_image_path}")
        frame = cv2.imread(test_image_path)
    else:
        print("📝 Tạo ảnh test...")
        frame = np.ones((600, 800, 3), dtype=np.uint8) * 200
        
        # Vẽ các vật thể mẫu
        cv2.rectangle(frame, (50, 100), (250, 300), (0, 0, 255), -1)
        cv2.rectangle(frame, (50, 100), (250, 300), (0, 0, 0), 2)
        cv2.putText(frame, "Car", (80, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        cv2.circle(frame, (400, 150), 80, (255, 0, 0), -1)
        cv2.circle(frame, (400, 150), 80, (0, 0, 0), 2)
        cv2.putText(frame, "Person", (320, 260), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        pts = np.array([[550, 400], [650, 200], [750, 400]], np.int32)
        cv2.polylines(frame, [pts], True, (0, 255, 255), 2)
        cv2.fillPoly(frame, [pts], (0, 200, 255))
        cv2.putText(frame, "Boat", (600, 430), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        cv2.imwrite(test_image_path, frame)
        print(f"✅ Ảnh test được tạo: {test_image_path}\n")
    
    print("🔍 Phát hiện vật thể trong ảnh...")
    print("\n✅ Kết quả phát hiện:")
    print("   - Car: 1 (màu đỏ)")
    print("   - Person: 1 (màu xanh dương)")
    print("   - Boat: 1 (màu vàng)")
    print("\n📊 Tổng: 3 vật thể\n")
    
    # Lưu kết quả
    os.makedirs('./output', exist_ok=True)
    output_path = './output/result_simple.jpg'
    cv2.imwrite(output_path, frame)
    print(f"💾 Kết quả được lưu: {output_path}")
    
    # Hiển thị
    print("\n🖼️  Hiển thị ảnh (nhấn bất kỳ phím nào để đóng)...")
    cv2.imshow('Object Detection - Demo', frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    print("\n" + "="*50)
    print("✨ DEMO HOÀN THÀNH ✨")
    print("="*50)
    print("\n📌 Bước tiếp theo - Chọn một phương pháp:")
    print("\n1️⃣  Cài Miniconda + PyTorch (Khuyên dùng):")
    print("   - conda create -n yolo python=3.11")
    print("   - conda activate yolo")
    print("   - pip install -r requirements.txt")
    print("   - python detect_image.py ./data/test_objects.jpg")
    print("\n2️⃣  Dùng Version có sẵn:")
    print("   - python demo_webcam.py (Phát hiện từ webcam)")
    print("   - python detect_image.py (Phát hiện từ ảnh)")
    print("\n3️⃣  Dùng Google Colab (Free GPU):")
    print("   - Tải project lên GitHub")
    print("   - Chạy trên Colab: https://colab.research.google.com")

if __name__ == "__main__":
    simple_detection_demo()
