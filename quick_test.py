"""
Script test đơn giản - tạo ảnh test và phát hiện vật thể
Không cần webcam hay internet
"""

import os
import cv2
import numpy as np
from pathlib import Path
import config

# Thử import detector
try:
    from detector import ObjectDetector
    print("✅ Import successful - using PyTorch version")
    use_pytorch = True
except ImportError as e:
    print(f"⚠️  PyTorch import failed: {e}")
    print("💡 Sẽ tạo ảnh test và thực hiện phát hiện cơ bản...")
    use_pytorch = False

def create_sample_image_with_objects():
    """Tạo ảnh test chứa các hình dạng có thể phát hiện được"""
    print("📝 Tạo ảnh test...")
    
    os.makedirs(config.DATA_DIR, exist_ok=True)
    output_path = os.path.join(config.DATA_DIR, "test_objects.jpg")
    
    # Tạo ảnh nền
    img = np.ones((600, 800, 3), dtype=np.uint8) * 200
    
    # Vẽ một số hình dạng (đại diện cho các vật thể)
    # Hình chữ nhật đỏ (đại diện xe)
    cv2.rectangle(img, (50, 100), (250, 300), (0, 0, 255), -1)
    cv2.rectangle(img, (50, 100), (250, 300), (0, 0, 0), 2)
    cv2.putText(img, "Car", (80, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Hình tròn xanh (đại diện người)
    cv2.circle(img, (400, 150), 80, (255, 0, 0), -1)
    cv2.circle(img, (400, 150), 80, (0, 0, 0), 2)
    cv2.putText(img, "Person", (320, 260), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Hình tam giác vàng (đại diện thuyền)
    pts = np.array([[550, 400], [650, 200], [750, 400]], np.int32)
    cv2.polylines(img, [pts], True, (0, 255, 255), 2)
    cv2.fillPoly(img, [pts], (0, 200, 255))
    cv2.putText(img, "Boat", (600, 430), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    cv2.imwrite(output_path, img)
    print(f"✅ Ảnh test được tạo: {output_path}")
    print(f"   Kích thước: {img.shape[1]}x{img.shape[0]}")
    
    return output_path

def main():
    print("🎯 Object Detection - Quick Test\n")
    
    # Tạo ảnh test
    image_path = create_sample_image_with_objects()
    
    if use_pytorch:
        try:
            # Khởi tạo detector
            print("\n🤖 Đang tải model YOLOv8 (lần đầu sẽ mất ~2-3 phút)...")
            detector = ObjectDetector()
            
            # Phát hiện vật thể
            print(f"\n🔍 Đang phát hiện vật thể...")
            frame, class_counts = detector.detect_and_count(image_path)
            
            # In kết quả
            print("\n✅ Phát hiện thành công!")
            print("📊 Kết quả:")
            total = 0
            for class_name, count in sorted(class_counts.items()):
                print(f"   ✓ {class_name}: {count}")
                total += count
            print(f"\n📈 Tổng vật thể phát hiện: {total}")
            
            # Lưu kết quả
            os.makedirs(config.OUTPUT_DIR, exist_ok=True)
            output_path = os.path.join(config.OUTPUT_DIR, 'result_quick_test.jpg')
            cv2.imwrite(output_path, frame)
            print(f"💾 Kết quả được lưu: {output_path}")
            
            # Hiển thị
            print("\n🖼️  Hiển thị ảnh (nhấn bất kỳ phím nào để đóng)...")
            cv2.imshow('Object Detection Result', frame)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            
        except Exception as e:
            print(f"\n❌ Lỗi: {e}")
            print("\n💡 Nếu gặp lỗi PyTorch, hãy chạy:")
            print("   pip install --upgrade torch")
    else:
        print("\n⚠️  PyTorch không khả dụng")
        print("\n💡 Hướng khắc phục:")
        print("1. Cài lại PyTorch CPU:")
        print("   pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu")
        print("\n2. Hoặc cài Miniconda:")
        print("   https://docs.conda.io/projects/miniconda/en/latest/")
        print("   conda install pytorch torchvision pytorch-cuda=11.8 -c pytorch -c nvidia")
        

if __name__ == "__main__":
    main()
