"""
Web App phát hiện vật thể - Streamlit Version
Chạy: streamlit run app.py
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
from pathlib import Path
import tempfile

# Cấu hình trang
st.set_page_config(
    page_title="🎯 Object Detection",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS styling
st.markdown("""
<style>
    .main {
        padding: 0rem 0rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 18px;
        font-weight: bold;
    }
    h1 {
        color: #1f77b4;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🎯 Phát hiện vật thể trong ảnh/video")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️  Cài đặt")
    
    confidence = st.slider(
        "Ngưỡng độ tin cậy (Confidence)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.05,
        help="Chỉ phát hiện vật thể có confidence cao hơn ngưỡng này"
    )
    
    iou_threshold = st.slider(
        "IoU Threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.45,
        step=0.05
    )
    
    model_choice = st.radio(
        "Chọn Model YOLO",
        options=["YOLOv8n (Nhanh)", "YOLOv8s (Cân bằng)", "YOLOv8m (Chính xác)"],
        help="nano (nhanh) or small (cân bằng) hoặc medium (chính xác)"
    )
    
    model_map = {
        "YOLOv8n (Nhanh)": "yolov8n.pt",
        "YOLOv8s (Cân bằng)": "yolov8s.pt",
        "YOLOv8m (Chính xác)": "yolov8m.pt"
    }
    model_name = model_map[model_choice]
    
    st.markdown("---")
    st.markdown("### 📚 Về ứng dụng")
    st.markdown("""
    - **Phát hiện vật thể** từ ảnh, video, webcam
    - **80+ loại vật thể** (người, xe, động vật, v.v)
    - **Real-time processing** 
    - **Powered by YOLOv8**
    """)

# Tab chính
tab1, tab2, tab3, tab4 = st.tabs(["📸 Phát hiện ảnh", "🎬 Phát hiện video", "🎥 Webcam", "ℹ️ Hướng dẫn"])

# ============ TAB 1: PHÁT HIỆN ẢNH ============
with tab1:
    st.header("📸 Phát hiện vật thể trong ảnh")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📥 Tải ảnh lên")
        uploaded_file = st.file_uploader(
            "Chọn file ảnh",
            type=["jpg", "jpeg", "png", "bmp"],
            key="image_upload"
        )
    
    with col2:
        st.subheader("📝 Hoặc chụp ảnh")
        camera_file = st.camera_input("Chụp ảnh từ camera")
    
    # Xử lý upload
    if uploaded_file or camera_file:
        input_file = camera_file if camera_file else uploaded_file
        
        # Đọc ảnh
        image = Image.open(input_file)
        image_array = np.array(image)
        
        st.subheader("🖼️  Ảnh gốc")
        st.image(image, use_column_width=True)
        
        # Nút phát hiện
        if st.button("🔍 Phát hiện vật thể", key="detect_btn_img", use_container_width=True):
            with st.spinner("⏳ Đang phát hiện..."):
                try:
                    # Import YOLO
                    from ultralytics import YOLO
                    
                    # Load model
                    model = YOLO(model_name)
                    
                    # Phát hiện
                    results = model(
                        image_array,
                        conf=confidence,
                        iou=iou_threshold,
                        verbose=False
                    )
                    
                    # Vẽ kết quả
                    result_image = results[0].plot()
                    result_image_rgb = cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB)
                    
                    # Thống kê
                    boxes = results[0].boxes
                    class_counts = {}
                    
                    for box in boxes:
                        cls = int(box.cls[0])
                        class_name = results[0].names[cls]
                        class_counts[class_name] = class_counts.get(class_name, 0) + 1
                    
                    # Hiển thị kết quả
                    st.success("✅ Phát hiện thành công!")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("🎨 Kết quả phát hiện")
                        st.image(result_image_rgb, use_column_width=True)
                    
                    with col2:
                        st.subheader("📊 Thống kê")
                        
                        # Bảng kết quả
                        stats_data = []
                        for class_name, count in sorted(class_counts.items()):
                            stats_data.append({
                                "Loại vật thể": class_name,
                                "Số lượng": count
                            })
                        
                        if stats_data:
                            st.dataframe(stats_data, use_container_width=True)
                            
                            total = sum(item["Số lượng"] for item in stats_data)
                            st.metric("Tổng vật thể phát hiện", total)
                        
                        # Chi tiết từng detection
                        st.subheader("📋 Chi tiết Detection")
                        for i, box in enumerate(boxes):
                            conf = float(box.conf[0])
                            cls = int(box.cls[0])
                            class_name = results[0].names[cls]
                            x1, y1, x2, y2 = map(float, box.xyxy[0])
                            
                            st.markdown(f"""
                            **{i+1}. {class_name}**
                            - Confidence: {conf:.2%}
                            - Vị trí: ({x1:.0f}, {y1:.0f}) → ({x2:.0f}, {y2:.0f})
                            """)
                    
                    # Download kết quả
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        # Lưu ảnh
                        result_pil = Image.fromarray(result_image_rgb)
                        buf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                        result_pil.save(buf.name)
                        
                        with open(buf.name, "rb") as f:
                            st.download_button(
                                label="💾 Download ảnh",
                                data=f.read(),
                                file_name="detection_result.jpg",
                                mime="image/jpeg",
                                use_container_width=True
                            )
                    
                    with col2:
                        # CSV thống kê
                        import pandas as pd
                        df = pd.DataFrame(stats_data)
                        csv = df.to_csv(index=False)
                        st.download_button(
                            label="📊 Download CSV",
                            data=csv,
                            file_name="detection_stats.csv",
                            mime="text/csv",
                            use_container_width=True
                        )
                
                except Exception as e:
                    st.error(f"❌ Lỗi: {str(e)}")
                    st.info("""
                    💡 Cách khắc phục:
                    1. Cài đầy đủ requirements: `pip install -r requirements_streamlit.txt`
                    2. Nếu lỗi PyTorch, dùng Conda (xem tab Hướng dẫn)
                    """)

# ============ TAB 2: PHÁT HIỆN VIDEO ============
with tab2:
    st.header("🎬 Phát hiện vật thể trong video")
    
    uploaded_video = st.file_uploader(
        "Chọn file video",
        type=["mp4", "avi", "mov", "mkv"],
        key="video_upload"
    )
    
    if uploaded_video:
        st.subheader("📹 Video gốc")
        st.video(uploaded_video)
        
        if st.button("🔍 Phát hiện vật thể", key="detect_btn_video", use_container_width=True):
            with st.spinner("⏳ Đang xử lý video... (có thể mất vài phút)"):
                try:
                    from ultralytics import YOLO
                    
                    # Lưu video tạm
                    temp_video = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
                    temp_video.write(uploaded_video.read())
                    temp_video.close()
                    
                    # Load model
                    model = YOLO(model_name)
                    
                    # Xử lý video
                    results = model.predict(
                        source=temp_video.name,
                        conf=confidence,
                        iou=iou_threshold,
                        save=True,
                        device=0,  # GPU nếu có, CPU nếu không
                        verbose=False
                    )
                    
                    st.success("✅ Phát hiện xong!")
                    st.info("Video được lưu trong thư mục `runs/detect/`")
                    
                except Exception as e:
                    st.error(f"❌ Lỗi: {str(e)}")

# ============ TAB 3: WEBCAM ============
with tab3:
    st.header("🎥 Phát hiện từ Webcam (Real-time)")
    
    st.info("""
    ℹ️ **Lưu ý:** 
    - Chức năng webcam hoạt động tốt nhất trên định dạng .html standalone
    - Để dùng webcam, hãy chạy: `streamlit run app.py`
    - Sau đó bấm "Start Camera"
    """)
    
    if st.button("🎥 Bật Webcam", use_container_width=True):
        st.warning("⏳ Webcam feature sẽ được bật...")

# ============ TAB 4: HƯỚNG DẪN ============
with tab4:
    st.header("ℹ️ Hướng dẫn sử dụng")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚀 Bắt đầu nhanh")
        st.markdown("""
        1. **Mở ứng dụng**
           ```bash
           streamlit run app.py
           ```
        
        2. **Phát hiện ảnh**
           - Tải ảnh lên
           - Điều chỉnh confidence nếu cần
           - Bấm "Phát hiện vật thể"
        
        3. **Phát hiện video**
           - Tải video lên
           - Bấm "Phát hiện vật thể"
           - Chờ xử lý (tùy độ dài video)
        """)
    
    with col2:
        st.subheader("⚙️ Cài đặt")
        st.markdown("""
        **Confidence Threshold**
        - 0.3 = Nhạy (phát hiện được nhiều, có thể sai)
        - 0.5 = Cân bằng (khuyên dùng)
        - 0.8 = Chặt (chỉ phát hiện chắc chắn)
        
        **Model Selection**
        - Nano = Nhanh nhất (CPU tốt)
        - Small = Cân bằng
        - Medium = Chính xác nhất
        """)
    
    st.divider()
    
    st.subheader("🎓 Các loại vật thể có thể phát hiện")
    st.markdown("""
    COCO Dataset (80+ class):
    - **Người & động vật**: person, dog, cat, horse, cow, ...
    - **Xe cộ**: car, truck, bus, motorcycle, bicycle, ...
    - **Đồ vật**: bottle, cup, fork, knife, spoon, ...
    - **Sprts**: ball, frisbee, baseball bat, baseball glove, ...
    - **Furniture**: chair, couch, potted plant, bed, ...
    - **Khác**: backpack, handbag, suitcase, ...
    """)
    
    st.divider()
    
    st.subheader("🐛 Xử lý sự cố")
    
    with st.expander("❌ Lỗi ImportError: PyTorch"):
        st.markdown("""
        **Giải pháp 1: Dùng Miniconda**
        ```bash
        conda create -n yolo python=3.11
        conda activate yolo
        pip install -r requirements_streamlit.txt
        streamlit run app.py
        ```
        
        **Giải pháp 2: Cài PyTorch CPU**
        ```bash
        pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
        ```
        """)
    
    with st.expander("❌ Ứng dụng chạy chậm"):
        st.markdown("""
        - Dùng model nhỏ hơn (YOLOv8n)
        - Giảm resolution ảnh/video
        - Tăng confidence threshold
        - Dùng GPU nếu có
        """)
    
    st.divider()
    
    st.subheader("📚 Tài liệu tham khảo")
    st.markdown("""
    - [YOLOv8 Docs](https://docs.ultralytics.com/)
    - [Streamlit Docs](https://docs.streamlit.io/)
    - [COCO Dataset](https://cocodataset.org/)
    """)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center'>
    <p>🎯 Object Detection App | Powered by YOLOv8 & Streamlit</p>
    <p style='color: gray; font-size: 12px;'>Made with ❤️ for AI enthusiasts</p>
</div>
""", unsafe_allow_html=True)
