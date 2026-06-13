"""
Script tải ảnh mẫu và test phát hiện vật thể
"""

import urllib.request
import os
from pathlib import Path
from detector import ObjectDetector
import cv2
import config

def download_sample_image():
    """Tải ảnh mẫu từ internet"""
    url = "https://images.unsplash.com/photo-1516146498512-a7eb72a811ba?w=800"
    output_path = os.path.join(config.DATA_DIR, "sample.jpg")
    
    os.makedirs(config.DATA_DIR, exist_ok=True)
    
    if os.path.exists(output_path):
        print(f"✅ File đã tồn tại: {output_path}")
        return output_path
    
    try:
        print(f"⏳ Đang tải ảnh mẫu...")
        urllib.request.urlretrieve(url, output_path)
        print(f"✅ Tải xong: {output_path}")
        return output_path
    except Exception as e:
        print(f"❌ Lỗi tải ảnh: {e}")
        # Tạo ảnh test đơn giản nếu không thể tải
        return create_test_image()

def create_test_image():
    """Tạo ảnh test nếu không thể tải từ internet"""
    import numpy as np
    print("📝 Tạo ảnh test...")
    
    os.makedirs(config.DATA_DIR, exist_ok=True)
    output_path = os.path.join(config.DATA_DIR, "test_image.jpg")
    
    # Tạo ảnh ngẫu nhiên
    img = np.random.rand(480, 640, 3) * 255
    cv2.imwrite(output_path, img.astype(np.uint8))
    print(f"✅ Ảnh test được tạo: {output_path}")
    
    return output_path

def main():
    print("🎯 Demo Object Detection\n")
    
    # Tải ảnh mẫu
    image_path = download_sample_image()
    
    # Khởi tạo detector
    print("\n🤖 Đang tải model YOLOv8...")
    detector = ObjectDetector()
    
    # Phát hiện vật thể
    print(f"\n🔍 Đang phát hiện vật thể trong: {image_path}")
    frame, class_counts = detector.detect_and_count(image_path)
    
    # In kết quả
    print("\n✅ Phát hiện thành công!")
    print("📊 Kết quả phát hiện:")
    total = 0
    for class_name, count in sorted(class_counts.items()):
        print(f"   ✓ {class_name}: {count}")
        total += count
    print(f"\n📈 Tổng vật thể phát hiện: {total}")
    
    # Lưu kết quả
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(config.OUTPUT_DIR, 'result_demo.jpg')
    cv2.imwrite(output_path, frame)
    print(f"💾 Kết quả được lưu tại: {output_path}")
    
    # Hiển thị
    print("\n🖼️  Hiển thị ảnh (nhấn phím bất kỳ để đóng)...")
    cv2.imshow('Object Detection Result', frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
