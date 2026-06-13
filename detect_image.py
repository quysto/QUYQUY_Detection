"""
Script phát hiện vật thể trong ảnh
Cách dùng: python detect_image.py <đường_dẫn_ảnh>
"""

import sys
import os
import cv2
from detector import ObjectDetector
import config
from pathlib import Path

def main():
    if len(sys.argv) < 2:
        print("⚠️  Cách dùng: python detect_image.py <đường_dẫn_ảnh>")
        print("\n📝 Ví dụ:")
        print("   python detect_image.py ./data/sample.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    # Khởi tạo detector
    detector = ObjectDetector()
    
    try:
        # Phát hiện vật thể
        print(f"🔍 Đang phát hiện vật thể trong: {image_path}")
        frame, class_counts = detector.detect_and_count(image_path)
        
        # In kết quả
        print("\n✅ Phát hiện thành công!")
        print("📊 Số lượng vật thể:")
        for class_name, count in class_counts.items():
            print(f"   - {class_name}: {count}")
        
        # Lưu kết quả
        if config.SAVE_RESULTS:
            os.makedirs(config.OUTPUT_DIR, exist_ok=True)
            output_path = os.path.join(config.OUTPUT_DIR, 'result_' + Path(image_path).name)
            cv2.imwrite(output_path, frame)
            print(f"\n💾 Kết quả được lưu tại: {output_path}")
        
        # Hiển thị ảnh
        if config.SHOW_RESULTS:
            print("\n🖼️  Hiển thị ảnh... (nhấn phím bất kỳ để đóng)")
            cv2.imshow('Object Detection', frame)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
    except FileNotFoundError as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
