# 📤 Hướng dẫn Push lên GitHub

## 🚀 Bước 1: Tạo repository trên GitHub

1. Vào https://github.com/new
2. Repository name: `object-detection`
3. Description: `YOLOv8-based object detection with GUI, CLI, and Web app`
4. Public hoặc Private (tùy chọn)
5. **Không tick** "Initialize this repository with a README"
6. Bấm "Create repository"

## 🔧 Bước 2: Khởi tạo Git (Lần đầu)

Mở PowerShell tại folder dự án:

```powershell
cd d:\vckkk\object_detection

# Khởi tạo git
git init

# Cấu hình git (nếu lần đầu)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Hoặc global config (cho tất cả project)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## 📝 Bước 3: Thêm files và Commit

```powershell
# Thêm tất cả files
git add .

# Kiểm tra files sẽ được upload
git status

# Commit lần đầu
git commit -m "Initial commit: YOLOv8 object detection project"
```

## 🔗 Bước 4: Kết nối GitHub và Push

```powershell
# Đổi tên branch main (nếu cần)
git branch -M main

# Thêm remote repository
git remote add origin https://github.com/YOUR_USERNAME/object-detection.git

# Push lên GitHub (lần đầu)
git push -u origin main
```

> **Lưu ý:** Thay `YOUR_USERNAME` bằng username GitHub của bạn

## 🔐 Bước 5: Authentication (Nếu cần)

Nếu GitHub yêu cầu login:

### **Option A: Personal Access Token (Khuyên dùng)**

1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Chọn scopes: `repo`, `workflow`
4. Copy token
5. Paste vào login khi GitHub yêu cầu

### **Option B: SSH Key (Professional)**

```powershell
# Tạo SSH key (nếu chưa có)
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
type $env:USERPROFILE\.ssh\id_ed25519.pub

# Vào GitHub → Settings → SSH Keys → Add new
# Paste public key
```

Sau đó:
```powershell
git remote set-url origin git@github.com:YOUR_USERNAME/object-detection.git
git push -u origin main
```

## ✅ Bước 6: Kiểm tra

Vào GitHub repository của bạn:
```
https://github.com/YOUR_USERNAME/object-detection
```

Bạn sẽ thấy tất cả files và README hiển thị.

---

## 📊 Files mà GitHub sẽ hiển thị

✅ README.md - Hiển thị trên repo home  
✅ LICENSE - MIT License  
✅ .gitignore - Bỏ qua file không cần  
✅ requirements.txt - Dependencies  
✅ setup.py & pyproject.toml - Package info  
✅ CONTRIBUTING.md - Hướng dẫn contribute  
✅ API.md - API documentation  
✅ HUONG_DAN_CHITIET.md - Detailed guide  

❌ `yolo/`, `output/`, `__pycache__/` - Bỏ qua (trong .gitignore)

---

## 🔄 Update sau khi push

Lần sau khi code thay đổi:

```powershell
# Thêm changes
git add .

# Commit
git commit -m "Mô tả thay đổi"

# Push
git push
```

---

## 🏷️ Tạo Release/Tag (Tùy chọn)

```powershell
# Tạo tag
git tag -a v1.0.0 -m "Version 1.0.0 - Initial release"

# Push tags
git push origin v1.0.0

# Hoặc push tất cả tags
git push origin --tags
```

---

## 🎯 Cấu trúc cuối cùng trên GitHub

```
your-username/object-detection/
├── 📄 README.md
├── 📄 HUONG_DAN_CHITIET.md
├── 📄 API.md
├── 📝 CONTRIBUTING.md
├── 📋 LICENSE (MIT)
├── 📦 requirements.txt
├── 📦 pyproject.toml
├── 📦 setup.py
├── 🔒 .gitignore
├── 🗂️ .github/
│   └── workflows/
│       └── tests.yml
├── 🐍 app.py (Streamlit)
├── 🖥️ gui_app.py (Tkinter)
├── 💻 cli.py (Command-line)
├── 🤖 detector.py (Core)
├── ⚙️ config.py
├── 🧪 quick_test.py
├── 📁 data/ (để ảnh/video ở đây)
└── 📁 output/ (kết quả lưu ở đây)
```

---

## 🚀 Tips thêm

1. **Badges** - Thêm vào README:
```markdown
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
```

2. **GitHub Pages** - Tạo docs từ Markdown

3. **Actions** - CI/CD tự động test code

4. **Discussions** - Q&A từ users

---

## 📞 Nếu gặp sự cố

**Lỗi: Permission denied (publickey)**
→ Setup SSH key hoặc dùng HTTPS token

**Lỗi: fatal: destination path exists and is not an empty directory**
→ Folder đã có git, thử `git add .` trực tiếp

**Lỗi: fatal: 'origin' does not appear to be a 'git' repository**
→ Chưa add remote, chạy: `git remote add origin <url>`

---

**🎉 Ready to GitHub! Good luck! 🚀**
