# -*- coding: utf-8 -*-
"""
System Validation Script
Checks if all components are properly installed
Python 2.6.4 Compatible
"""
import sys
import os

def check_python_version():
    """Check Python version"""
    print("\n1. Checking Python Version...")
    version = sys.version
    print("   Python: %s" % version)
    
    if sys.version_info[0] == 2 and sys.version_info[1] == 6:
        print("   [OK] Python 2.6.x detected")
        return True
    else:
        print("   [WARNING] Expected Python 2.6.x, found %d.%d" % (sys.version_info[0], sys.version_info[1]))
        return False


def check_werkzeug():
    """Check Werkzeug installation"""
    print("\n2. Checking Werkzeug...")
    try:
        import werkzeug
        version = werkzeug.__version__
        print("   Version: %s" % version)
        if version.startswith('0.9'):
            print("   [OK] Werkzeug 0.9.x installed")
            return True
        else:
            print("   [WARNING] Expected 0.9.x, found %s" % version)
            return False
    except ImportError as e:
        print("   [ERROR] Werkzeug not installed: %s" % str(e))
        return False


def check_jinja2():
    """Check Jinja2 installation"""
    print("\n3. Checking Jinja2...")
    try:
        import jinja2
        version = jinja2.__version__
        print("   Version: %s" % version)
        if version.startswith('2.6'):
            print("   [OK] Jinja2 2.6 installed")
            return True
        else:
            print("   [WARNING] Expected 2.6, found %s" % version)
            return False
    except ImportError as e:
        print("   [ERROR] Jinja2 not installed: %s" % str(e))
        return False


def check_pywin32():
    """Check pywin32 installation"""
    print("\n4. Checking pywin32...")
    try:
        import win32com.client
        print("   [OK] pywin32 installed")
        return True
    except ImportError as e:
        print("   [ERROR] pywin32 not installed: %s" % str(e))
        return False


def check_sqlite():
    """Check SQLite"""
    print("\n5. Checking SQLite...")
    try:
        import sqlite3
        version = sqlite3.sqlite_version
        print("   Version: %s" % version)
        print("   [OK] SQLite available (built-in)")
        return True
    except ImportError as e:
        print("   [ERROR] SQLite not available: %s" % str(e))
        return False


def check_rtlab():
    """Check RT-LAB installation"""
    print("\n6. Checking RT-LAB v11...")
    
    possible_paths = [
        r'C:\OPAL-RT\RT-LABv11',
        r'C:\OPAL-RT\RT-LAB v11',
        r'C:\Program Files\OPAL-RT Technologies\RT-LAB v11',
        r'C:\Program Files (x86)\OPAL-RT Technologies\RT-LAB v11',
    ]
    
    found = False
    for path in possible_paths:
        if os.path.exists(path):
            print("   Found: %s" % path)
            found = True
            
            # Check for Python API
            python_api = os.path.join(path, 'common', 'python')
            if os.path.exists(python_api):
                print("   Python API: %s" % python_api)
                print("   [OK] RT-LAB v11 installed with Python API")
                return True
            else:
                print("   [WARNING] Python API not found at: %s" % python_api)
    
    if not found:
        print("   [WARNING] RT-LAB v11 not found in standard locations")
        print("   Please verify RT-LAB installation path")
        return False
    
    return found


def check_matlab():
    """Check MATLAB R2012b installation"""
    print("\n7. Checking MATLAB R2012b...")
    
    possible_paths = [
        r'C:\Program Files\MATLAB\R2012b',
        r'C:\Program Files (x86)\MATLAB\R2012b',
    ]
    
    found = False
    for path in possible_paths:
        if os.path.exists(path):
            print("   Found: %s" % path)
            found = True
            print("   [OK] MATLAB R2012b installed")
            return True
    
    if not found:
        print("   [WARNING] MATLAB R2012b not found in standard locations")
        print("   MATLAB integration may not work")
        return False
    
    return found


def check_application_structure():
    """Check application file structure"""
    print("\n8. Checking Application Structure...")
    
    base_dir = os.path.dirname(__file__)
    
    required_files = [
        'app.py',
        'config.py',
        'init_db.py',
        'requirements.txt',
        os.path.join('utils', 'db.py'),
        os.path.join('utils', 'auth_utils.py'),
        os.path.join('utils', 'matlab_validator.py'),
        os.path.join('utils', 'rtlab_wrapper.py'),
        os.path.join('routes', 'auth.py'),
        os.path.join('routes', 'dashboard.py'),
        os.path.join('routes', 'rtlab.py'),
        os.path.join('templates', 'base.html'),
        os.path.join('templates', 'login.html'),
        os.path.join('templates', 'dashboard.html'),
        os.path.join('static', 'css', 'style.css'),
        os.path.join('static', 'js', 'main.js'),
    ]
    
    all_found = True
    for file_path in required_files:
        full_path = os.path.join(base_dir, file_path)
        if os.path.exists(full_path):
            print("   [OK] %s" % file_path)
        else:
            print("   [ERROR] Missing: %s" % file_path)
            all_found = False
    
    return all_found


def check_directories():
    """Check required directories"""
    print("\n9. Checking Directories...")
    
    base_dir = os.path.dirname(__file__)
    
    required_dirs = [
        'uploads',
        'results',
        'instance',
        'logs',
        'static',
        'templates',
        'utils',
        'routes',
        'models',
    ]
    
    all_found = True
    for dir_name in required_dirs:
        dir_path = os.path.join(base_dir, dir_name)
        if os.path.exists(dir_path):
            print("   [OK] %s/" % dir_name)
        else:
            print("   [WARNING] Missing: %s/ (will be created)" % dir_name)
    
    return True


def main():
    """Run all validation checks"""
    print("=" * 70)
    print("RT-LAB MATLAB Web Application - System Validation")
    print("=" * 70)
    
    checks = [
        ("Python Version", check_python_version),
        ("Werkzeug", check_werkzeug),
        ("Jinja2", check_jinja2),
        ("pywin32", check_pywin32),
        ("SQLite", check_sqlite),
        ("RT-LAB", check_rtlab),
        ("MATLAB", check_matlab),
        ("Application Files", check_application_structure),
        ("Directories", check_directories),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print("   [ERROR] Check failed: %s" % str(e))
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 70)
    print("VALIDATION SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print("%-40s %s" % (name, status))
    
    print("-" * 70)
    print("Total: %d/%d checks passed" % (passed, total))
    print("=" * 70)
    
    if passed == total:
        print("\n[SUCCESS] All checks passed!")
        print("\nYou can now run the application:")
        print("  python app.py")
    else:
        print("\n[WARNING] Some checks failed!")
        print("\nPlease fix the issues above before running the application.")
        print("See OFFLINE_INSTALLATION.md for installation instructions.")
    
    print("\n" + "=" * 70)
    
    return passed == total


if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print("\n[ERROR] Validation failed: %s" % str(e))
        import traceback
        traceback.print_exc()
        sys.exit(1)
