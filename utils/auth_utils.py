# -*- coding: utf-8 -*-
"""
Authentication utilities for Python 2.6.4
"""
import hashlib
import os
import binascii
from datetime import datetime, timedelta


def generate_password_hash(password, salt=None):
    """
    Generate password hash using SHA-256
    Python 2.6 compatible version
    """
    if salt is None:
        # Generate new random salt
        salt_bytes = os.urandom(32)
        salt_hex = binascii.hexlify(salt_bytes)
    else:
        # Salt provided as hex string
        salt_hex = salt
        salt_bytes = binascii.unhexlify(salt)
    
    # Use PBKDF2-like approach with multiple iterations
    pwd_hash = password
    for i in range(10000):  # 10000 iterations
        pwd_hash = hashlib.sha256(pwd_hash + salt_hex).hexdigest()
    
    # Return salt and hash combined
    return salt_hex + ':' + pwd_hash


def check_password_hash(stored_hash, password):
    """
    Check password against stored hash
    Python 2.6 compatible version
    """
    try:
        salt_hex, expected_hash = stored_hash.split(':')
        # Generate hash with same salt
        pwd_hash = password
        for i in range(10000):
            pwd_hash = hashlib.sha256(pwd_hash + salt_hex).hexdigest()
        return pwd_hash == expected_hash
    except Exception as e:
        print "Password check error:", str(e)
        return False


def generate_session_id():
    """Generate random session ID"""
    return binascii.hexlify(os.urandom(32))


def get_session_expiry(hours=1):
    """Get session expiry datetime"""
    return datetime.now() + timedelta(hours=hours)


def is_safe_path(basedir, path):
    """Check if path is safe (no directory traversal)"""
    # Resolve absolute paths
    basedir = os.path.abspath(basedir)
    path = os.path.abspath(path)
    
    # Check if path starts with basedir
    return path.startswith(basedir)


def sanitize_filename(filename):
    """Sanitize filename to prevent security issues"""
    # Remove path separators
    filename = filename.replace('/', '_').replace('\\', '_')
    
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', ':', '"', '|', '?', '*', '\0']
    for char in dangerous_chars:
        filename = filename.replace(char, '')
    
    # Limit length
    if len(filename) > 255:
        name, ext = os.path.splitext(filename)
        filename = name[:255-len(ext)] + ext
    
    return filename
