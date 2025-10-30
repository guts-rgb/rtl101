# Troubleshooting Guide - RT-LAB MATLAB Web Application

## Common Issues and Solutions

---

### 1. Python Version Issues

#### Issue: "Wrong Python version"

**Symptoms:**

- Error: "Python 2.7+ required"
- Packages fail to install

**Solution:**

```cmd
python --version
```

Should show: `Python 2.6.4`

If wrong version:

1. Uninstall other Python versions
2. Ensure Python 2.6.4 is in system PATH
3. Use full path: `C:\Python26\python.exe app.py`

---

### 2. Dependency Installation Failures

#### Issue: "Cannot install Werkzeug"

**Symptoms:**

- `pip install` fails
- "No matching distribution found"

**Solution:**

```cmd
# Use exact version from .tar.gz file
cd D:\dependencies\Werkzeug-0.9.6
python setup.py install
```

#### Issue: "pywin32 not working"

**Symptoms:**

- `ImportError: No module named win32com`
- RT-LAB/MATLAB integration fails

**Solution:**

1. Verify Python architecture (32-bit vs 64-bit):

```cmd
python -c "import struct; print struct.calcsize('P') * 8"
```

2. Download matching pywin32:
   - 32-bit → `pywin32-218.win32-py2.6.exe`
   - 64-bit → `pywin32-218.win-amd64-py2.6.exe`
3. Run installer as Administrator

---

### 3. Database Issues

#### Issue: "Database locked"

**Symptoms:**

- "database is locked" error
- Cannot create users

**Solution:**

1. Stop all application instances
2. Delete lock file:

```cmd
del C:\rtlab_app\instance\app.db-journal
```

3. Restart application

#### Issue: "Table does not exist"

**Symptoms:**

- SQL errors about missing tables
- Fresh install issues

**Solution:**

```cmd
# Reinitialize database
del C:\rtlab_app\instance\app.db
python init_db.py
```

---

### 4. RT-LAB Integration Issues

#### Issue: "RT-LAB API not found"

**Symptoms:**

- `ImportError: No module named RtlabApi`
- RT-LAB functions don't work

**Solution:**

1. **Find RT-LAB Python API:**

```cmd
dir /s "RtlabApi.py" C:\OPAL-RT\
```

2. **Add to Python path manually:**

Edit `rtlab_wrapper.py` and add exact path:

```python
# Add your RT-LAB path here
sys.path.insert(0, r'C:\OPAL-RT\RT-LABv11\common\python')
```

3. **Set environment variable:**

```cmd
setx PYTHONPATH "C:\OPAL-RT\RT-LABv11\common\python;%PYTHONPATH%"
```

#### Issue: "RT-LAB operations fail"

**Symptoms:**

- Load/Build/Start buttons don't work
- "API not available" message

**Solution:**

1. **Check RT-LAB service is running:**

```cmd
sc query "RT-LAB*"
```

2. **Verify RT-LAB installation:**

- Open RT-LAB manually
- Try loading a model
- Check if RT-LAB works outside the web app

3. **Update `rtlab_wrapper.py` with correct API calls:**
   - RT-LAB v11 may have different API than documented
   - Consult RT-LAB v11 Python API documentation
   - Test API calls in Python console first

---

### 5. MATLAB Integration Issues

#### Issue: "MATLAB COM interface fails"

**Symptoms:**

- Cannot connect to MATLAB
- COM errors

**Solution:**

1. **Register MATLAB COM server:**

```cmd
cd C:\Program Files\MATLAB\R2012b\bin\win32
matlab -regserver
```

2. **Test COM connection:**

```python
import win32com.client
matlab = win32com.client.Dispatch('Matlab.Application')
print matlab.Execute("disp('Hello')")
```

3. **Run MATLAB as Administrator** (first time)

---

### 6. File Upload Issues

#### Issue: "File upload fails"

**Symptoms:**

- "No file selected" error
- Upload button doesn't work

**Solution:**

1. **Check file size** (must be < 10MB)
2. **Verify .m extension** (case-sensitive on some systems)
3. **Check upload folder permissions:**

```cmd
icacls C:\rtlab_app\uploads
```

4. **Create upload directory:**

```cmd
mkdir C:\rtlab_app\uploads
```

---

### 7. Validation Errors

#### Issue: "False validation errors"

**Symptoms:**

- Valid .m files marked as invalid
- Syntax errors that aren't real

**Solution:**

1. **Check file encoding** (should be ASCII or UTF-8)
2. **Verify MATLAB R2012b syntax** (not newer versions)
3. **Review validation warnings** (they may be informational only)

#### Issue: "RT-LAB functions not detected"

**Symptoms:**

- "No RT-LAB functions detected" warning
- Functions are present but not found

**Solution:**

Update `matlab_validator.py` to add your RT-LAB function names:

```python
RTLAB_FUNCTIONS = [
    'YourCustomFunction',  # Add here
    'OP_LOAD_MODEL',
    # ... existing functions
]
```

---

### 8. Web Interface Issues

#### Issue: "Cannot access http://localhost:5000"

**Symptoms:**

- Browser shows "Cannot connect"
- Page doesn't load

**Solution:**

1. **Check if server is running:**

```cmd
netstat -an | findstr :5000
```

2. **Try different port:**
   Edit `config.py`:

```python
PORT = 8080  # Change port
```

3. **Check firewall:**

```cmd
netsh advfirewall firewall add rule name="RTLab Web" dir=in action=allow protocol=TCP localport=5000
```

4. **Try different address:**

- `http://127.0.0.1:5000`
- `http://[PC-IP]:5000`

---

### 9. Session/Login Issues

#### Issue: "Cannot login"

**Symptoms:**

- Invalid credentials (with correct password)
- Session expires immediately

**Solution:**

1. **Reset admin password:**

```python
python -c "
from utils.db import Database
from utils.auth_utils import generate_password_hash
from config import Config
db = Database(Config.DATABASE_PATH)
hash = generate_password_hash('newpassword123')
db.execute('UPDATE users SET password_hash=? WHERE username=?', (hash, 'admin'))
print 'Password reset to: newpassword123'
"
```

2. **Clear old sessions:**

```cmd
python -c "from utils.db import Database; from config import Config; Database(Config.DATABASE_PATH).cleanup_sessions()"
```

3. **Check browser cookies** (clear site data)

---

### 10. Performance Issues

#### Issue: "Application is slow"

**Symptoms:**

- Pages take long to load
- Uploads timeout

**Solution:**

1. **Disable debug mode in production:**
   Edit `config.py`:

```python
DEBUG = False
```

2. **Clean old uploads:**

```cmd
rd /s /q C:\rtlab_app\uploads\*
rd /s /q C:\rtlab_app\results\*
```

3. **Vacuum database:**

```cmd
sqlite3 C:\rtlab_app\instance\app.db "VACUUM;"
```

---

### 11. Windows 8.1 Specific Issues

#### Issue: "Permission denied"

**Symptoms:**

- Cannot create files
- Cannot start server

**Solution:**

1. **Run as Administrator:**

```cmd
runas /user:Administrator "python C:\rtlab_app\app.py"
```

2. **Disable UAC temporarily** (during development)

3. **Set folder permissions:**

```cmd
icacls C:\rtlab_app /grant Users:F /t
```

---

### 12. Offline Environment Issues

#### Issue: "Trying to download packages"

**Symptoms:**

- Application tries to access internet
- Pip download errors

**Solution:**

1. **Disable pip index:**

```cmd
pip install --no-index --find-links=C:\dependencies <package>
```

2. **Set offline mode:**

```cmd
set PIP_NO_INDEX=1
set PIP_FIND_LINKS=C:\dependencies
```

3. **Use setuptools directly:**

```cmd
python setup.py install
```

---

## Quick Diagnostic Commands

```cmd
:: Check Python version
python --version

:: Check installed packages
python -c "import werkzeug, jinja2, win32com.client; print 'All OK'"

:: Check database
python -c "from utils.db import Database; from config import Config; print Database(Config.DATABASE_PATH).fetchall('SELECT * FROM users')"

:: Test RT-LAB path
python -c "import os; print os.path.exists(r'C:\OPAL-RT\RT-LABv11')"

:: Test server
curl http://localhost:5000
```

---

## Getting Help

If issues persist:

1. **Check logs:**

   - `C:\rtlab_app\logs\`
   - Console output when running `python app.py`

2. **Run validation:**

```cmd
python validate_system.py
```

3. **Check system info:**

```cmd
python -c "import sys; print sys.version; print sys.path"
```

4. **Test individual components:**

```cmd
:: Test database
python init_db.py

:: Test validation
python -c "from utils.matlab_validator import validate_matlab_file; print validate_matlab_file('test.m')"

:: Test RT-LAB wrapper
python -c "from utils.rtlab_wrapper import get_rtlab_instance; print get_rtlab_instance().get_status()"
```

---

## Emergency Recovery

If application is completely broken:

```cmd
:: 1. Stop all Python processes
taskkill /F /IM python.exe

:: 2. Backup data
xcopy C:\rtlab_app\instance C:\backup\instance /E /I
xcopy C:\rtlab_app\uploads C:\backup\uploads /E /I

:: 3. Fresh install
rd /s /q C:\rtlab_app
xcopy D:\rtlab_install\project-t2 C:\rtlab_app /E /I

:: 4. Restore data
xcopy C:\backup\instance C:\rtlab_app\instance /E /I
xcopy C:\backup\uploads C:\rtlab_app\uploads /E /I

:: 5. Reinitialize (skips if DB exists)
python init_db.py

:: 6. Restart
python app.py
```

---

**Last Updated**: October 29, 2025  
**Target Environment**: Windows 8.1, Python 2.6.4, RT-LAB v11.0.8.13
