"""
Command-line tool để phát hiện vật thể trong ảnh/video
Cách dùng: python cli.py detect image_file [--model yolov8n] [--conf 0.5]
"""

import argparse
import cv2
from pathlib import Path
import sys

def detect_image(image_path, model="yolov8n", confidence=0.5):
    """Phát hiện vật thể trong ảnh"""
    print(f"\n🔍 Phát hiện vật thể trong: {image_path}")
    print(f"📊 Model: {model}, Confidence: {confidence}")
    
    try:
        from ultralytics import YOLO
        
        # Load image
        if not Path(image_path).exists():
            print(f"❌ File không tồn tại: {image_path}")
            return
        
        img = cv2.imread(image_path)
        if img is None:
            print(f"❌ Không thể đọc ảnh: {image_path}")
            return
        
        # Load model
        print("📦 Tải model...")
        model_obj = YOLO(f"{model}.pt")
        
        # Detect
        print("⏳ Đang phát hiện...")
        results = model_obj(img, conf=confidence, verbose=False)
        
        # Process results
        boxes = results[0].boxes
        class_counts = {}
        
        print(f"\n✅ Phát hiện thành công! Tìm thấy {len(boxes)} vật thể:\n")
        
        for box in boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            class_name = results[0].names[cls]
            
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
            print(f"  • {class_name}: {conf:.2%}")
        
        print("\n📊 Thống kê:")
        for class_name, count in sorted(class_counts.items()):
            print(f"  {class_name}: {count}")
        print(f"  Tổng: {len(boxes)}")
        
        # Save result
        result_img = results[0].plot()
        output_path = f"output/result_{Path(image_path).stem}.jpg"
        Path("output").mkdir(exist_ok=True)
        cv2.imwrite(output_path, result_img)
        print(f"\n💾 Kết quả lưu tại: {output_path}")
        
        # Display
        cv2.imshow("Detection Result", result_img)
        print("\n🖼️  Nhấn bất kỳ phím nào để đóng...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    except ImportError:
        print("❌ YOLO module chưa cài. Hãy chạy: pip install ultralytics")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)

def detect_video(video_path, model="yolov8n", confidence=0.5):
    """Phát hiện vật thể trong video"""
    print(f"\n🎬 Phát hiện vật thể trong video: {video_path}")
    
    try:
        from ultralytics import YOLO
        
        if not Path(video_path).exists():
            print(f"❌ File không tồn tại: {video_path}")
            return
        
        print("📦 Tải model...")
        model_obj = YOLO(f"{model}.pt")
        
        print("⏳ Đang xử lý video...")
        Path("output").mkdir(exist_ok=True)
        output_path = f"output/result_{Path(video_path).stem}.mp4"
        
        # Detect and save
        results = model_obj.predict(
            source=video_path,
            conf=confidence,
            save=True,
            device=0
        )
        
        print(f"\n✅ Hoàn thành!")
        print(f"💾 Video đã lưu trong thư mục: output/")
        
    except ImportError:
        print("❌ YOLO module chưa cài. Hãy chạy: pip install ultralytics")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="🎯 Object Detection CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ:
  python cli.py detect image.jpg
  python cli.py detect video.mp4 --model yolov8s --conf 0.6
  python cli.py detect image.jpg --model yolov8m
        """
    )
    
    parser.add_argument(
        "command",
        choices=["detect"],
        help="Lệnh cần thực hiện"
    )
    
    parser.add_argument(
        "file",
        help="Đường dẫn file ảnh/video"
    )
    
    parser.add_argument(
        "--model", "-m",
        default="yolov8n",
        choices=["yolov8n", "yolov8s", "yolov8m", "yolov8l", "yolov8x"],
        help="Model YOLO (default: yolov8n)"
    )
    
    parser.add_argument(
        "--conf", "-c",
        type=float,
        default=0.5,
        help="Confidence threshold (default: 0.5)"
    )
    
    args = parser.parse_args()
    
    file_path = Path(args.file)
    
    if not file_path.exists():
        print(f"❌ File không tồn tại: {args.file}")
        sys.exit(1)
    
    # Detect file type
    if file_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp']:
        detect_image(str(file_path), args.model, args.conf)
    elif file_path.suffix.lower() in ['.mp4', '.avi', '.mov', '.mkv']:
        detect_video(str(file_path), args.model, args.conf)
    else:
        print(f"❌ File type không hỗ trợ: {file_path.suffix}")
        sys.exit(1)

if __name__ == "__main__":
    main()
