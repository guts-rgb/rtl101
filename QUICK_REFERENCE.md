# Quick Reference Card - RT-LAB MATLAB Web Application

## 🚀 Installation (3 Commands)

```cmd
python -m pip install --no-index --find-links=D:\dependencies -r requirements.txt
python init_db.py
python app.py
```

## 🔑 Default Credentials

- **Username**: `admin`
- **Password**: `admin123`
- **URL**: http://localhost:5000

## 📦 Required Downloads (5 Files)

1. Werkzeug-0.9.6.tar.gz
2. Jinja2-2.6.tar.gz
3. MarkupSafe-0.15.tar.gz
4. passlib-1.6.5.tar.gz
5. pywin32-218.win32-py2.6.exe (or win-amd64 for 64-bit)

## 🔧 System Requirements

- Windows 8.1
- Python 2.6.4
- RT-LAB v11.0.8.13
- MATLAB R2012b
- No internet connection needed

## 📁 Important Paths

| Item        | Path                           |
| ----------- | ------------------------------ |
| Application | `C:\rtlab_app\`                |
| Database    | `C:\rtlab_app\instance\app.db` |
| Uploads     | `C:\rtlab_app\uploads\`        |
| Results     | `C:\rtlab_app\results\`        |
| Logs        | `C:\rtlab_app\logs\`           |

## ⚡ Quick Commands

### Start Server

```cmd
cd C:\rtlab_app
python app.py
```

### Validate System

```cmd
python validate_system.py
```

### Reset Database

```cmd
del instance\app.db
python init_db.py
```

### Check Python Version

```cmd
python --version
```

Expected: `Python 2.6.4`

### Verify Installation

```cmd
python -c "import werkzeug, jinja2, win32com.client; print 'OK'"
```

## 🎯 RT-LAB Operations

| Operation  | Endpoint           | Method |
| ---------- | ------------------ | ------ |
| Get Status | `/rtlab/status`    | GET    |
| Load Model | `/rtlab/load/<id>` | POST   |
| Build      | `/rtlab/build`     | POST   |
| Start      | `/rtlab/start`     | POST   |
| Stop       | `/rtlab/stop`      | POST   |
| Reset      | `/rtlab/reset`     | POST   |

## 🔒 Security Checklist

- [ ] Change default admin password
- [ ] Update SECRET_KEY in config.py
- [ ] Set DEBUG = False in production
- [ ] Restrict network access
- [ ] Backup database regularly

## 🐛 Quick Troubleshooting

| Issue            | Solution                   |
| ---------------- | -------------------------- |
| Import Error     | Check package installation |
| Cannot Login     | Run `python init_db.py`    |
| Port 5000 Busy   | Change PORT in config.py   |
| RT-LAB Not Found | Update paths in config.py  |
| Database Locked  | Delete .db-journal file    |

## 📝 File Upload Workflow

1. **Login** → Dashboard
2. **Upload** → Select .m file
3. **Validate** → Auto check syntax
4. **Load** → Send to RT-LAB
5. **Build** → Compile model
6. **Execute** → Start/Stop/Reset

## 🔢 Configuration (config.py)

```python
HOST = '0.0.0.0'           # Server address
PORT = 5000                # Server port
DEBUG = True               # Debug mode
MAX_CONTENT_LENGTH = 16MB  # Upload limit
SECRET_KEY = 'change-me'   # Session key
```

## 📊 Database Quick Queries

### List All Users

```cmd
python -c "from utils.db import Database; from config import Config; print Database(Config.DATABASE_PATH).fetchall('SELECT username, email FROM users')"
```

### Count Uploads

```cmd
python -c "from utils.db import Database; from config import Config; print Database(Config.DATABASE_PATH).fetchone('SELECT COUNT(*) FROM uploads')"
```

### Reset Admin Password

```cmd
python -c "from utils.db import Database; from utils.auth_utils import generate_password_hash; from config import Config; db = Database(Config.DATABASE_PATH); db.execute('UPDATE users SET password_hash=? WHERE username=?', (generate_password_hash('newpass'), 'admin')); print 'Password updated'"
```

## 🌐 URLs

| Page      | URL                             |
| --------- | ------------------------------- |
| Login     | http://localhost:5000/login     |
| Register  | http://localhost:5000/register  |
| Dashboard | http://localhost:5000/dashboard |
| Upload    | http://localhost:5000/upload    |

## 📄 RT-LAB Functions Detected

```
OP_LOAD_MODEL          OpalConnect
OP_BUILD_MODEL         OpalLoadModel
OP_START_SIMULATION    OpalCompile
OP_STOP_SIMULATION     OpalExecute
OP_RESET_SIMULATION    OpalPause
OpalSetParameterValue  OpalReset
```

## 🔄 Startup Procedure

1. Install Python 2.6.4
2. Install pywin32-218
3. Install other packages
4. Copy application files
5. Run `python init_db.py`
6. Run `python validate_system.py`
7. Run `python app.py`
8. Open browser to http://localhost:5000
9. Login with admin/admin123
10. Upload test file

## 💾 Backup Procedure

```cmd
:: Backup database
copy instance\app.db backup\app_%DATE%.db

:: Backup uploads
xcopy /E /I uploads backup\uploads_%DATE%

:: Backup configuration
copy config.py backup\config_%DATE%.py
```

## 🚨 Emergency Recovery

```cmd
taskkill /F /IM python.exe
xcopy /E /I C:\backup\instance instance
python init_db.py
python app.py
```

## 📞 Support

| Issue Type     | Document                |
| -------------- | ----------------------- |
| Installation   | OFFLINE_INSTALLATION.md |
| Downloads      | PACKAGE_DOWNLOADS.md    |
| Errors         | TROUBLESHOOTING.md      |
| General Info   | README.md               |
| Complete Guide | PROJECT_SUMMARY.md      |

## ⚙️ System Validation Output

Expected when running `python validate_system.py`:

```
1. [PASS] Python Version
2. [PASS] Werkzeug
3. [PASS] Jinja2
4. [PASS] pywin32
5. [PASS] SQLite
6. [PASS] RT-LAB
7. [PASS] MATLAB
8. [PASS] Application Files
9. [PASS] Directories

Total: 9/9 checks passed
```

---

**Print this card for quick reference during installation and operation!**
