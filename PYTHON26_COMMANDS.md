# IMPORTANT: Python 2.6 Command Reference

## ⚠️ Critical Information

On systems with multiple Python versions installed (like Python 3.10 and Python 2.6), you **MUST** use the Python launcher to specify version 2.6:

### ❌ WRONG (will use Python 3.10):

```cmd
python app.py
python init_db.py
pip install werkzeug
```

### ✅ CORRECT (uses Python 2.6):

```cmd
py -2.6 app.py
py -2.6 init_db.py
py -2.6 -m pip install werkzeug
```

---

## Quick Commands for Python 2.6

### Application Commands

```cmd
# Initialize database
py -2.6 init_db.py

# Validate system
py -2.6 validate_system.py

# Run application
py -2.6 app.py
```

### Installation Commands

```cmd
# Install from offline directory
py -2.6 -m pip install --no-index --find-links=D:\dependencies -r requirements.txt

# Install individual package
py -2.6 -m pip install --no-index --find-links=D:\dependencies Werkzeug==0.9.6

# Manual install from extracted tar.gz
cd Werkzeug-0.9.6
py -2.6 setup.py install
```

### Diagnostic Commands

```cmd
# Check Python version
py -2.6 --version

# Verify imports
py -2.6 -c "import werkzeug, jinja2, win32com.client; print 'All OK'"

# Check database
py -2.6 -c "from utils.db import Database; from config import Config; print Database(Config.DATABASE_PATH).fetchall('SELECT username FROM users')"

# Test password hash
py -2.6 -c "from utils.auth_utils import generate_password_hash, check_password_hash; h = generate_password_hash('admin123'); print 'Hash:', h[:50]; print 'Check:', check_password_hash(h, 'admin123')"
```

### Database Management

```cmd
# Reset admin password
py -2.6 -c "from utils.db import Database; from utils.auth_utils import generate_password_hash; from config import Config; db = Database(Config.DATABASE_PATH); db.execute('UPDATE users SET password_hash=? WHERE username=?', (generate_password_hash('admin123'), 'admin')); print 'Password reset to admin123'"

# List users
py -2.6 -c "from utils.db import Database; from config import Config; users = Database(Config.DATABASE_PATH).fetchall('SELECT * FROM users'); print users"

# Clean sessions
py -2.6 -c "from utils.db import Database; from config import Config; Database(Config.DATABASE_PATH).cleanup_sessions()"
```

---

## Why This Matters

When you run `python` on a system with both Python 2.6 and Python 3.10:

- `python` typically points to the **newer version** (3.10)
- Code written for Python 2.6 will **fail** with syntax errors in Python 3.10
- Dependencies for Python 2.6 are **different** from Python 3.10

**Solution**: Always use `py -2.6` to explicitly select Python 2.6.4

---

## Updating Your Workflow

1. **Replace all `python` commands** with `py -2.6`
2. **Before any operation**, verify Python version:
   ```cmd
   py -2.6 --version
   ```
3. **Set an alias** (optional, PowerShell):
   ```powershell
   Set-Alias python26 "py -2.6"
   python26 app.py
   ```

---

## Common Scenarios

### Starting the Application

```cmd
cd D:\VS\Python\internship\project-t2
py -2.6 app.py
```

### First-Time Setup

```cmd
# 1. Install dependencies (from CD/USB at D:\dependencies)
cd D:\VS\Python\internship\project-t2
py -2.6 -m pip install --no-index --find-links=D:\dependencies -r requirements.txt

# 2. Initialize database
py -2.6 init_db.py

# 3. Validate system
py -2.6 validate_system.py

# 4. Start server
py -2.6 app.py
```

### Troubleshooting Login Issues

```cmd
# Check if admin user exists
py -2.6 -c "from utils.db import Database; from config import Config; users = Database(Config.DATABASE_PATH).fetchall('SELECT username, email FROM users'); print 'Users:', users"

# Recreate admin user
py -2.6 init_db.py

# Or manually reset password
py -2.6 -c "from utils.db import Database; from utils.auth_utils import generate_password_hash; from config import Config; db = Database(Config.DATABASE_PATH); db.execute('UPDATE users SET password_hash=? WHERE username=?', (generate_password_hash('admin123'), 'admin')); print 'Done'"
```

---

## Environment Check Script

Save as `check_env.cmd`:

```cmd
@echo off
echo Checking Python 2.6 environment...
echo.

echo Python 2.6 version:
py -2.6 --version
echo.

echo Python 3.x version (default python):
python --version
echo.

echo Testing Python 2.6 imports:
py -2.6 -c "import sys; print 'Python:', sys.version"
py -2.6 -c "import werkzeug; print 'Werkzeug:', werkzeug.__version__"
py -2.6 -c "import jinja2; print 'Jinja2:', jinja2.__version__"
py -2.6 -c "import win32com.client; print 'pywin32: OK'"
echo.

echo All checks complete!
pause
```

---

**Remember**: For this project with Python 2.6.4, ALWAYS use `py -2.6` instead of `python`!
