"""
Desktop App phát hiện vật thể - Tkinter Version
Chạy: python gui_app.py
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np
import threading
import os
from pathlib import Path

class ObjectDetectionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Object Detection App")
        self.root.geometry("1200x700")
        self.root.resizable(True, True)
        
        # Variables
        self.image_path = None
        self.result_image = None
        self.model = None
        
        # Setup UI
        self.setup_ui()
        self.load_model()
    
    def setup_ui(self):
        """Tạo giao diện"""
        # Header
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill=tk.X, padx=20, pady=10)
        
        title = ttk.Label(header_frame, text="🎯 Object Detection", font=("Arial", 24, "bold"))
        title.pack(side=tk.LEFT)
        
        subtitle = ttk.Label(header_frame, text="Phát hiện vật thể từ ảnh/video", font=("Arial", 10))
        subtitle.pack(side=tk.LEFT, padx=20)
        
        # Main content
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = ttk.LabelFrame(main_frame, text="⚙️  Điều khiển", width=250)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=5)
        
        # Load image button
        btn_load = ttk.Button(
            left_panel,
            text="📸 Tải ảnh",
            command=self.load_image
        )
        btn_load.pack(fill=tk.X, padx=10, pady=5)
        
        # Detect button
        btn_detect = ttk.Button(
            left_panel,
            text="🔍 Phát hiện vật thể",
            command=self.detect_objects
        )
        btn_detect.pack(fill=tk.X, padx=10, pady=5)
        
        # Save result button
        btn_save = ttk.Button(
            left_panel,
            text="💾 Lưu kết quả",
            command=self.save_result
        )
        btn_save.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Separator(left_panel, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10, pady=10)
        
        # Settings
        ttk.Label(left_panel, text="Confidence:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.confidence_var = tk.DoubleVar(value=0.5)
        confidence_scale = ttk.Scale(
            left_panel,
            from_=0.0,
            to=1.0,
            variable=self.confidence_var,
            orient=tk.HORIZONTAL
        )
        confidence_scale.pack(fill=tk.X, padx=10, pady=5)
        
        self.confidence_label = ttk.Label(left_panel, text="0.50", font=("Arial", 9))
        self.confidence_label.pack(anchor=tk.W, padx=10)
        
        confidence_scale.config(command=self.update_confidence_label)
        
        # Model selection
        ttk.Label(left_panel, text="Model:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.model_var = tk.StringVar(value="yolov8n")
        
        for model_name in ["yolov8n (Nhanh)", "yolov8s (Cân bằng)", "yolov8m (Chính xác)"]:
            ttk.Radiobutton(
                left_panel,
                text=model_name,
                variable=self.model_var,
                value=model_name.split()[0]
            ).pack(anchor=tk.W, padx=20, pady=3)
        
        ttk.Separator(left_panel, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10, pady=10)
        
        # Status
        ttk.Label(left_panel, text="Status:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.status_label = ttk.Label(left_panel, text="🟢 Ready", foreground="green")
        self.status_label.pack(anchor=tk.W, padx=10, pady=5)
        
        # Right panel - Images
        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        # Original image
        img_frame1 = ttk.LabelFrame(right_panel, text="Ảnh gốc")
        img_frame1.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.original_label = ttk.Label(img_frame1, text="Chưa tải ảnh", foreground="gray")
        self.original_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Result image
        img_frame2 = ttk.LabelFrame(right_panel, text="Kết quả phát hiện")
        img_frame2.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        self.result_label = ttk.Label(img_frame2, text="Chưa phát hiện", foreground="gray")
        self.result_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def update_confidence_label(self, value):
        """Cập nhật label confidence"""
        self.confidence_label.config(text=f"{float(value):.2f}")
    
    def load_model(self):
        """Load YOLO model"""
        try:
            from ultralytics import YOLO
            self.yolo_loaded = True
            self.update_status("🟢 Ready", "green")
        except ImportError:
            self.yolo_loaded = False
            self.update_status("❌ PyTorch not found", "red")
            messagebox.showwarning(
                "Lỗi",
                "PyTorch chưa được cài.\n\n"
                "Hãy chạy:\n"
                "pip install -r requirements.txt"
            )
    
    def update_status(self, text, color):
        """Cập nhật status"""
        self.status_label.config(text=text, foreground=color)
        self.root.update()
    
    def load_image(self):
        """Tải ảnh"""
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp"), ("All files", "*.*")]
        )
        
        if path:
            self.image_path = path
            
            # Hiển thị ảnh gốc
            image = Image.open(path)
            image.thumbnail((400, 400), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            
            self.original_label.config(image=photo, text="")
            self.original_label.image = photo
            
            self.update_status(f"✅ Ảnh loaded: {Path(path).name}", "blue")
    
    def detect_objects(self):
        """Phát hiện vật thể"""
        if not self.image_path:
            messagebox.showwarning("Cảnh báo", "Vui lòng tải ảnh trước!")
            return
        
        if not self.yolo_loaded:
            messagebox.showerror("Lỗi", "PyTorch không khả dụng!")
            return
        
        # Chạy trong thread riêng để không block UI
        thread = threading.Thread(target=self._detect_worker)
        thread.start()
    
    def _detect_worker(self):
        """Worker thread cho phát hiện"""
        try:
            self.update_status("⏳ Đang phát hiện...", "orange")
            
            from ultralytics import YOLO
            
            # Load model
            model_name = self.model_var.get()
            model = YOLO(f"{model_name}.pt")
            
            # Phát hiện
            image_array = cv2.imread(self.image_path)
            results = model(
                image_array,
                conf=self.confidence_var.get(),
                verbose=False
            )
            
            # Vẽ kết quả
            result_image = results[0].plot()
            
            # Lưu kết quả
            self.result_image = result_image
            
            # Hiển thị ảnh kết quả
            result_pil = Image.fromarray(cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB))
            result_pil.thumbnail((400, 400), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(result_pil)
            
            self.result_label.config(image=photo, text="")
            self.result_label.image = photo
            
            # Thống kê
            boxes = results[0].boxes
            class_counts = {}
            for box in boxes:
                cls = int(box.cls[0])
                class_name = results[0].names[cls]
                class_counts[class_name] = class_counts.get(class_name, 0) + 1
            
            # Tạo message
            message = "✅ Phát hiện thành công!\n\n"
            message += "Kết quả:\n"
            for class_name, count in sorted(class_counts.items()):
                message += f"  • {class_name}: {count}\n"
            message += f"\nTổng: {len(boxes)} vật thể"
            
            self.update_status(message, "green")
            
        except Exception as e:
            self.update_status(f"❌ Lỗi: {str(e)}", "red")
            messagebox.showerror("Lỗi", f"Lỗi phát hiện:\n{str(e)}")
    
    def save_result(self):
        """Lưu kết quả"""
        if self.result_image is None:
            messagebox.showwarning("Cảnh báo", "Vui lòng phát hiện vật thể trước!")
            return
        
        path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All files", "*.*")]
        )
        
        if path:
            cv2.imwrite(path, self.result_image)
            messagebox.showinfo("Thành công", f"Đã lưu tại:\n{path}")
            self.update_status(f"💾 Saved: {Path(path).name}", "green")

def main():
    root = tk.Tk()
    app = ObjectDetectionGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
