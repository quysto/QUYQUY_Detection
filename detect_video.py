"""
Script phát hiện vật thể trong video
Cách dùng: python detect_video.py <đường_dẫn_video> [đường_dẫn_output]
"""

import sys
import os
from detector import ObjectDetector
import config
from pathlib import Path

def main():
    if len(sys.argv) < 2:
        print("⚠️  Cách dùng: python detect_video.py <đường_dẫn_video> [đường_dẫn_output]")
        print("\n📝 Ví dụ:")
        print("   python detect_video.py ./data/sample.mp4")
        print("   python detect_video.py ./data/sample.mp4 ./output/result.mp4")
        sys.exit(1)
    
    video_path = sys.argv[1]
    
    # Đường dẫn output
    if len(sys.argv) >= 3:
        output_path = sys.argv[2]
    else:
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)
        video_name = Path(video_path).stem
        output_path = os.path.join(config.OUTPUT_DIR, f'result_{video_name}.mp4')
    
    # Khởi tạo detector
    detector = ObjectDetector()
    
    try:
        print(f"🎬 Đang xử lý video: {video_path}")
        detector.detect_video(video_path, output_path)
        
    except FileNotFoundError as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
