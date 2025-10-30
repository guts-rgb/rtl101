# Package Download Links for Offline Installation

## Critical Information

**Target Environment**: Windows 8.1, Python 2.6.4, RT-LAB v11.0.8.13, MATLAB R2012b

---

## Download These Files (On Internet-Connected PC)

### 1. Werkzeug 0.9.6

- **URL**: https://pypi.org/project/Werkzeug/0.9.6/#files
- **Filename**: `Werkzeug-0.9.6.tar.gz`
- **Size**: ~428 KB
- **MD5**: Check on PyPI page

**Alternative Download**:

```
https://files.pythonhosted.org/packages/source/W/Werkzeug/Werkzeug-0.9.6.tar.gz
```

---

### 2. Jinja2 2.6

- **URL**: https://pypi.org/project/Jinja2/2.6/#files
- **Filename**: `Jinja2-2.6.tar.gz`
- **Size**: ~389 KB
- **MD5**: Check on PyPI page

**Alternative Download**:

```
https://files.pythonhosted.org/packages/source/J/Jinja2/Jinja2-2.6.tar.gz
```

---

### 3. MarkupSafe 0.15

- **URL**: https://pypi.org/project/MarkupSafe/0.15/#files
- **Filename**: `MarkupSafe-0.15.tar.gz`
- **Size**: ~12 KB
- **MD5**: Check on PyPI page

**Alternative Download**:

```
https://files.pythonhosted.org/packages/source/M/MarkupSafe/MarkupSafe-0.15.tar.gz
```

---

### 4. passlib 1.6.5

- **URL**: https://pypi.org/project/passlib/1.6.5/#files
- **Filename**: `passlib-1.6.5.tar.gz`
- **Size**: ~649 KB
- **MD5**: Check on PyPI page

**Alternative Download**:

```
https://files.pythonhosted.org/packages/source/p/passlib/passlib-1.6.5.tar.gz
```

---

### 5. pywin32 Build 218 ⚠️ IMPORTANT

**MUST match your Python architecture (32-bit or 64-bit)**

#### Check Your Python Architecture First:

```cmd
python -c "import struct; print('%d-bit' % (struct.calcsize('P') * 8))"
```

#### For 32-bit Python 2.6:

- **URL**: https://sourceforge.net/projects/pywin32/files/pywin32/Build%20218/
- **Filename**: `pywin32-218.win32-py2.6.exe`
- **Size**: ~8 MB

**Direct Link**:

```
https://downloads.sourceforge.net/project/pywin32/pywin32/Build%20218/pywin32-218.win32-py2.6.exe
```

#### For 64-bit Python 2.6:

- **URL**: https://sourceforge.net/projects/pywin32/files/pywin32/Build%20218/
- **Filename**: `pywin32-218.win-amd64-py2.6.exe`
- **Size**: ~9 MB

**Direct Link**:

```
https://downloads.sourceforge.net/project/pywin32/pywin32/Build%20218/pywin32-218.win-amd64-py2.6.exe
```

---

## Quick Download Script (PowerShell)

Save this as `download_packages.ps1` and run on internet-connected PC:

```powershell
# Create download directory
$downloadDir = "C:\rtlab_dependencies"
New-Item -ItemType Directory -Force -Path $downloadDir
Set-Location $downloadDir

# Download packages
$packages = @{
    "Werkzeug-0.9.6.tar.gz" = "https://files.pythonhosted.org/packages/source/W/Werkzeug/Werkzeug-0.9.6.tar.gz"
    "Jinja2-2.6.tar.gz" = "https://files.pythonhosted.org/packages/source/J/Jinja2/Jinja2-2.6.tar.gz"
    "MarkupSafe-0.15.tar.gz" = "https://files.pythonhosted.org/packages/source/M/MarkupSafe/MarkupSafe-0.15.tar.gz"
    "passlib-1.6.5.tar.gz" = "https://files.pythonhosted.org/packages/source/p/passlib/passlib-1.6.5.tar.gz"
}

foreach ($file in $packages.Keys) {
    Write-Host "Downloading $file..."
    Invoke-WebRequest -Uri $packages[$file] -OutFile $file
}

Write-Host "`nDownloads complete!"
Write-Host "Files saved to: $downloadDir"
Write-Host "`nDon't forget to download pywin32 manually from SourceForge!"
```

---

## Alternative: Use pip download (if pip available)

```cmd
mkdir C:\rtlab_dependencies
cd C:\rtlab_dependencies

pip download Werkzeug==0.9.6
pip download Jinja2==2.6
pip download MarkupSafe==0.15
pip download passlib==1.6.5
```

**Note**: This downloads .whl files if available, otherwise .tar.gz

---

## Verification Checksums

After downloading, verify file integrity:

### Werkzeug 0.9.6

- **SHA256**: (check PyPI page)
- **File size**: ~428 KB

### Jinja2 2.6

- **SHA256**: (check PyPI page)
- **File size**: ~389 KB

### MarkupSafe 0.15

- **SHA256**: (check PyPI page)
- **File size**: ~12 KB

### passlib 1.6.5

- **SHA256**: (check PyPI page)
- **File size**: ~649 KB

---

## What to Download Summary

✅ **5 files total**:

1. ✅ Werkzeug-0.9.6.tar.gz
2. ✅ Jinja2-2.6.tar.gz
3. ✅ MarkupSafe-0.15.tar.gz
4. ✅ passlib-1.6.5.tar.gz
5. ✅ pywin32-218.xxxxx.exe (choose 32-bit OR 64-bit based on your Python)

---

## Transfer to Offline PC

### Option 1: CD/DVD

1. Burn all files to CD/DVD
2. Include the entire `project-t2` folder
3. Include `OFFLINE_INSTALLATION.md` guide

### Option 2: USB Drive

1. Copy all files to USB drive:

```
USB:\
├── dependencies\
│   ├── Werkzeug-0.9.6.tar.gz
│   ├── Jinja2-2.6.tar.gz
│   ├── MarkupSafe-0.15.tar.gz
│   ├── passlib-1.6.5.tar.gz
│   └── pywin32-218.xxxxx.exe
├── project-t2\
│   ├── app.py
│   ├── config.py
│   ├── ... (all files)
└── OFFLINE_INSTALLATION.md
```

---

## Installation Order (On Offline PC)

1. **Install pywin32 FIRST** (double-click .exe installer)
2. **Install Python packages** (in any order):
   - MarkupSafe (dependency of Jinja2)
   - Jinja2
   - Werkzeug
   - passlib

---

## Troubleshooting Downloads

### Issue: "SSL Certificate Error"

**Solution**:

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
```

### Issue: "Access Denied on PyPI"

**Solution**: Use alternative download methods:

1. Try direct links provided above
2. Use browser to download manually
3. Use wget or curl if available

### Issue: "Cannot extract .tar.gz on Windows"

**Solution**:

- Install 7-Zip: https://www.7-zip.org/
- Or use online PC to extract, then copy extracted folders

---

## Alternative Package Sources

If PyPI is blocked/slow, try these mirrors:

### China Mirror (Tsinghua)

```
https://pypi.tuna.tsinghua.edu.cn/simple/
```

### European Mirror

```
https://pypi.org/simple/
```

### Use pip with mirror:

```cmd
pip download --index-url https://pypi.tuna.tsinghua.edu.cn/simple/ Werkzeug==0.9.6
```

---

## Complete Offline Package Bundle

**Recommended**: Download everything as one bundle

### Create Complete Bundle:

```cmd
:: On internet PC
mkdir C:\rtlab_complete_bundle
cd C:\rtlab_complete_bundle

:: Download dependencies
mkdir dependencies
cd dependencies
:: ... download all packages here ...
cd ..

:: Copy application
xcopy D:\path\to\project-t2 application\ /E /I

:: Copy documentation
copy application\OFFLINE_INSTALLATION.md .
copy application\TROUBLESHOOTING.md .
copy application\README.md .

:: Create bundle
tar -czf rtlab_complete_bundle.tar.gz *
:: OR use 7-Zip to create .zip file
```

---

## Final Checklist

Before transferring to offline PC:

- [ ] Downloaded Werkzeug 0.9.6
- [ ] Downloaded Jinja2 2.6
- [ ] Downloaded MarkupSafe 0.15
- [ ] Downloaded passlib 1.6.5
- [ ] Downloaded correct pywin32 (32-bit OR 64-bit)
- [ ] Copied entire project-t2 folder
- [ ] Included OFFLINE_INSTALLATION.md
- [ ] Included TROUBLESHOOTING.md
- [ ] Verified all file sizes
- [ ] Tested extraction (if using .tar.gz)

---

**Document Version**: 1.0  
**Last Updated**: October 29, 2025  
**For**: Windows 8.1, Python 2.6.4, RT-LAB v11.0.8.13
