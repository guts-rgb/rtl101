# -*- coding: utf-8 -*-
"""
Database Initialization Script
Python 2.6.4 Compatible
"""
import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from config import Config
from utils.db import Database
from utils.auth_utils import generate_password_hash


def init_database():
    """Initialize the database"""
    print("=" * 60)
    print("RT-LAB MATLAB Web App - Database Initialization")
    print("=" * 60)
    
    # Initialize config
    Config.init_app()
    
    # Create database
    print("\n1. Creating database at: %s" % Config.DATABASE_PATH)
    db = Database(Config.DATABASE_PATH)
    
    # Initialize schema
    print("2. Initializing database schema...")
    db.init_schema()
    print("   - Users table created")
    print("   - Uploads table created")
    print("   - Sessions table created")
    
    # Check if admin user exists
    admin = db.get_user_by_username('admin')
    
    if admin:
        print("\n3. Admin user already exists")
        print("   Username: admin")
    else:
        print("\n3. Creating default admin user...")
        password_hash = generate_password_hash('admin123')
        success = db.create_user('admin', 'admin@localhost', password_hash)
        
        if success:
            print("   Username: admin")
            print("   Password: admin123")
            print("   Email: admin@localhost")
            print("\n   ** IMPORTANT: Change the password after first login! **")
        else:
            print("   ERROR: Failed to create admin user")
            return False
    
    print("\n" + "=" * 60)
    print("Database initialized successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Open browser: http://localhost:5000")
    print("3. Login with: admin / admin123")
    print("=" * 60)
    
    return True


if __name__ == '__main__':
    try:
        init_database()
    except Exception as e:
        print("\nERROR: Database initialization failed")
        print("Error: %s" % str(e))
        import traceback
        traceback.print_exc()
        sys.exit(1)
