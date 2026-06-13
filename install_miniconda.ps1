# Tải Miniconda và cài đặt
$minicondaUrl = "https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe"
$installerPath = "$env:TEMP\Miniconda3-latest-Windows-x86_64.exe"

Write-Host "📥 Đang tải Miniconda3..." -ForegroundColor Cyan

# Tải file
if (-not (Test-Path $installerPath)) {
    try {
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        (New-Object System.Net.WebClient).DownloadFile($minicondaUrl, $installerPath)
        Write-Host "✅ Tải xong!" -ForegroundColor Green
    }
    catch {
        Write-Host "❌ Lỗi tải file: $_" -ForegroundColor Red
        Write-Host "💡 Vui lòng tải thủ công tại: $minicondaUrl" -ForegroundColor Yellow
        exit 1
    }
}

# Cài đặt
Write-Host "`n🔧 Đang cài đặt Miniconda..." -ForegroundColor Cyan
$installDir = "$env:USERPROFILE\Miniconda3"

& $installerPath /S /D=$installDir

Write-Host "✅ Cài đặt xong!" -ForegroundColor Green
Write-Host "📝 Miniconda được cài tại: $installDir" -ForegroundColor Yellow

# Thêm vào PATH
Write-Host "`n🔗 Đang cấu hình PATH..." -ForegroundColor Cyan
$condaBin = "$installDir\Scripts"
$env:PATH = "$env:PATH;$condaBin"

Write-Host "✅ Hoàn tất!" -ForegroundColor Green
Write-Host "`n💡 Vui lòng khởi động lại terminal để thay đổi có hiệu lực" -ForegroundColor Yellow
