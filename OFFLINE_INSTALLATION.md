# Offline Installation Guide for RT-LAB MATLAB Web Application

## Python 2.6.4 - Windows 8.1

This guide explains how to install all dependencies on a PC with **no internet connection**.

---

## Overview

Since your target PC has **no internet**, you need to:

1. Download all packages on a PC with internet
2. Copy them to a CD/USB drive
3. Install from the CD/USB on the offline PC

---

## Step 1: Download Dependencies (On PC with Internet)

### 1.1 Create Download Directory

```cmd
mkdir C:\rtlab_dependencies
cd C:\rtlab_dependencies
```

### 1.2 Download Required Packages

**CRITICAL**: Python 2.6.4 requires **specific old versions** of packages!

#### Option A: Download from PyPI Archive

Visit these URLs and download the files:

1. **Werkzeug 0.9.6**

   - URL: https://pypi.org/project/Werkzeug/0.9.6/#files
   - File: `Werkzeug-0.9.6.tar.gz`

2. **Jinja2 2.6**

   - URL: https://pypi.org/project/Jinja2/2.6/#files
   - File: `Jinja2-2.6.tar.gz`

3. **MarkupSafe 0.15**

   - URL: https://pypi.org/project/MarkupSafe/0.15/#files
   - File: `MarkupSafe-0.15.tar.gz`

4. **passlib 1.6.5**

   - URL: https://pypi.org/project/passlib/1.6.5/#files
   - File: `passlib-1.6.5.tar.gz`

5. **pywin32 Build 218**
   - URL: https://sourceforge.net/projects/pywin32/files/pywin32/Build%20218/
   - Files (choose based on your Python):
     - **32-bit Python 2.6**: `pywin32-218.win32-py2.6.exe`
     - **64-bit Python 2.6**: `pywin32-218.win-amd64-py2.6.exe`

#### Option B: Use pip download (if pip is available)

```cmd
pip download Werkzeug==0.9.6 -d C:\rtlab_dependencies
pip download Jinja2==2.6 -d C:\rtlab_dependencies
pip download MarkupSafe==0.15 -d C:\rtlab_dependencies
pip download passlib==1.6.5 -d C:\rtlab_dependencies
```

**Note**: pywin32 must be downloaded manually from SourceForge.

### 1.3 Verify Downloads

Your `C:\rtlab_dependencies` folder should contain:

```
Werkzeug-0.9.6.tar.gz
Jinja2-2.6.tar.gz
MarkupSafe-0.15.tar.gz
passlib-1.6.5.tar.gz
pywin32-218.win32-py2.6.exe  (or .win-amd64-py2.6.exe)
```

### 1.4 Copy Application Files

Also copy your entire `project-t2` folder to the CD/USB.

---

## Step 2: Transfer to Offline PC

1. Burn files to CD or copy to USB drive
2. Insert CD/USB into offline PC
3. Copy everything to `D:\rtlab_install` (or any location)

---

## Step 3: Install on Offline PC

### 3.1 Verify Python 2.6.4

```cmd
python --version
```

Should show: `Python 2.6.4`

### 3.2 Install pywin32 First

Double-click the pywin32 installer:

```
pywin32-218.win32-py2.6.exe
```

Follow the installation wizard.

### 3.3 Install Other Packages

**Method 1: Using pip (if available)**

```cmd
cd D:\rtlab_install\dependencies
python -m pip install --no-index --find-links=. Werkzeug==0.9.6
python -m pip install --no-index --find-links=. Jinja2==2.6
python -m pip install --no-index --find-links=. MarkupSafe==0.15
python -m pip install --no-index --find-links=. passlib==1.6.5
```

**Method 2: Manual Installation (if pip not available)**

```cmd
cd D:\rtlab_install\dependencies

:: Extract and install Werkzeug
tar -xzf Werkzeug-0.9.6.tar.gz
cd Werkzeug-0.9.6
python setup.py install
cd ..

:: Extract and install Jinja2
tar -xzf Jinja2-2.6.tar.gz
cd Jinja2-2.6
python setup.py install
cd ..

:: Extract and install MarkupSafe
tar -xzf MarkupSafe-0.15.tar.gz
cd MarkupSafe-0.15
python setup.py install
cd ..

:: Extract and install passlib
tar -xzf passlib-1.6.5.tar.gz
cd passlib-1.6.5
python setup.py install
cd ..
```

**Note**: If `tar` command not available on Windows 8.1, use WinRAR or 7-Zip to extract `.tar.gz` files.

### 3.4 Verify Installation

```cmd
python -c "import werkzeug; print werkzeug.__version__"
python -c "import jinja2; print jinja2.__version__"
python -c "import win32com.client; print 'pywin32 OK'"
```

Expected output:

```
0.9.6
2.6
pywin32 OK
```

---

## Step 4: Setup Application

### 4.1 Copy Application Files

```cmd
cd D:\rtlab_install
xcopy /E /I project-t2 C:\rtlab_app
```

### 4.2 Initialize Database

```cmd
cd C:\rtlab_app
python init_db.py
```

Expected output:

```
============================================================
RT-LAB MATLAB Web App - Database Initialization
============================================================

1. Creating database at: C:\rtlab_app\instance\app.db
2. Initializing database schema...
   - Users table created
   - Uploads table created
   - Sessions table created

3. Creating default admin user...
   Username: admin
   Password: admin123
   Email: admin@localhost

   ** IMPORTANT: Change the password after first login! **

============================================================
Database initialized successfully!
============================================================
```

### 4.3 Configure RT-LAB Path (if needed)

If RT-LAB is installed in a non-standard location, edit `config.py`:

```python
RTLAB_POSSIBLE_PATHS = [
    r'C:\Your\Custom\RT-LAB\Path',  # Add your path here
    r'C:\OPAL-RT\RT-LABv11',
    # ... existing paths
]
```

---

## Step 5: Run Application

### 5.1 Start Server

```cmd
cd C:\rtlab_app
python app.py
```

Expected output:

```
============================================================
RT-LAB MATLAB Web Application
Python Version: 2.6.4
============================================================

Starting server on http://0.0.0.0:5000
Press Ctrl+C to stop
```

### 5.2 Access Application

Open browser and navigate to:

```
http://localhost:5000
```

Login with:

- **Username**: `admin`
- **Password**: `admin123`

---

## Troubleshooting

### Issue 1: "No module named werkzeug"

**Solution**: Werkzeug not installed correctly. Reinstall:

```cmd
cd D:\rtlab_install\dependencies\Werkzeug-0.9.6
python setup.py install
```

### Issue 2: "ImportError: No module named win32com"

**Solution**: Run pywin32 installer again:

```cmd
D:\rtlab_install\dependencies\pywin32-218.win32-py2.6.exe
```

### Issue 3: RT-LAB functions not working

**Solution**:

1. Verify RT-LAB v11 installation path in `config.py`
2. Add RT-LAB Python API to system path manually:

```cmd
set PYTHONPATH=C:\OPAL-RT\RT-LABv11\common\python;%PYTHONPATH%
```

### Issue 4: Database errors

**Solution**: Delete and reinitialize:

```cmd
del C:\rtlab_app\instance\app.db
python init_db.py
```

### Issue 5: Port 5000 already in use

**Solution**: Change port in `config.py`:

```python
PORT = 8080  # Or any free port
```

---

## Security Notes

1. **Change default password** immediately after first login
2. Keep `instance/app.db` secure (contains user data)
3. Update `SECRET_KEY` in `config.py` for production use
4. Restrict network access to trusted users only

---

## File Locations Summary

- **Application**: `C:\rtlab_app\`
- **Database**: `C:\rtlab_app\instance\app.db`
- **Uploads**: `C:\rtlab_app\uploads\`
- **Results**: `C:\rtlab_app\results\`
- **Logs**: `C:\rtlab_app\logs\`

---

## Next Steps

1. ✅ Install all dependencies
2. ✅ Initialize database
3. ✅ Start application
4. ✅ Login and change password
5. ✅ Test file upload
6. ✅ Verify RT-LAB integration
7. ✅ Configure for production use

---

## Support

For issues specific to:

- **Python 2.6.4**: Check package versions match exactly
- **RT-LAB v11**: Verify installation path and Python API
- **MATLAB R2012b**: Ensure COM interface is enabled
- **Windows 8.1**: Run as Administrator if needed

---

**Document Version**: 1.0  
**Last Updated**: October 29, 2025  
**Target Environment**: Windows 8.1, Python 2.6.4, RT-LAB v11.0.8.13
