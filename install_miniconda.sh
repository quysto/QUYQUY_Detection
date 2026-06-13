#!/bin/bash
# Script cài đặt Miniconda cho Linux/Mac

echo "📥 Đang tải Miniconda3..."
curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh

echo "🔧 Đang cài đặt..."
bash Miniconda3-latest-Linux-x86_64.sh -b -p $HOME/miniconda3

echo "🔗 Đang khởi tạo Conda..."
$HOME/miniconda3/bin/conda init

echo "✅ Hoàn tất! Vui lòng khởi động lại terminal"
echo "💡 Sau đó chạy: conda create -n yolo python=3.11"
