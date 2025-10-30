# -*- coding: utf-8 -*-
"""
Simple Database Helper for Python 2.6.4
Uses sqlite3 built-in module
"""
import sqlite3
import os
from datetime import datetime


class Database(object):
    """Simple database wrapper for SQLite"""
    
    def __init__(self, db_path):
        self.db_path = db_path
        self._ensure_db_exists()
    
    def _ensure_db_exists(self):
        """Ensure database directory exists"""
        db_dir = os.path.dirname(self.db_path)
        if not os.path.exists(db_dir):
            os.makedirs(db_dir)
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Access columns by name
        return conn
    
    def execute(self, query, params=None):
        """Execute a query and return cursor"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        conn.commit()
        conn.close()
        return cursor
    
    def fetchone(self, query, params=None):
        """Fetch one result"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        return result
    
    def fetchall(self, query, params=None):
        """Fetch all results"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return results
    
    def init_schema(self):
        """Initialize database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Uploads table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS uploads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                filename TEXT NOT NULL,
                filepath TEXT NOT NULL,
                status TEXT DEFAULT 'uploaded',
                validation_status TEXT,
                validation_errors TEXT,
                rtlab_status TEXT,
                rtlab_log TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Sessions table (for session management)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_user(self, username, email, password_hash):
        """Create a new user"""
        query = '''
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        '''
        try:
            self.execute(query, (username, email, password_hash))
            return True
        except sqlite3.IntegrityError:
            return False
    
    def get_user_by_username(self, username):
        """Get user by username"""
        query = 'SELECT * FROM users WHERE username = ?'
        return self.fetchone(query, (username,))
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        query = 'SELECT * FROM users WHERE id = ?'
        return self.fetchone(query, (user_id,))
    
    def create_upload(self, user_id, filename, filepath):
        """Create upload record"""
        query = '''
            INSERT INTO uploads (user_id, filename, filepath)
            VALUES (?, ?, ?)
        '''
        cursor = self.execute(query, (user_id, filename, filepath))
        return cursor.lastrowid
    
    def get_uploads_by_user(self, user_id, limit=20):
        """Get user uploads"""
        query = '''
            SELECT * FROM uploads 
            WHERE user_id = ? 
            ORDER BY created_at DESC 
            LIMIT ?
        '''
        return self.fetchall(query, (user_id, limit))
    
    def get_upload_by_id(self, upload_id):
        """Get upload by ID"""
        query = 'SELECT * FROM uploads WHERE id = ?'
        return self.fetchone(query, (upload_id,))
    
    def update_upload_status(self, upload_id, status, **kwargs):
        """Update upload status and other fields"""
        fields = ['status = ?']
        values = [status]
        
        for key, value in kwargs.items():
            fields.append('%s = ?' % key)
            values.append(value)
        
        values.append(upload_id)
        
        query = '''
            UPDATE uploads 
            SET %s, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''' % ', '.join(fields)
        
        self.execute(query, tuple(values))
    
    def create_session(self, session_id, user_id, expires_at):
        """Create session"""
        query = '''
            INSERT INTO sessions (session_id, user_id, expires_at)
            VALUES (?, ?, ?)
        '''
        self.execute(query, (session_id, user_id, expires_at))
    
    def get_session(self, session_id):
        """Get session"""
        query = '''
            SELECT s.*, u.username, u.email 
            FROM sessions s
            JOIN users u ON s.user_id = u.id
            WHERE s.session_id = ? AND s.expires_at > CURRENT_TIMESTAMP
        '''
        return self.fetchone(query, (session_id,))
    
    def delete_session(self, session_id):
        """Delete session"""
        query = 'DELETE FROM sessions WHERE session_id = ?'
        self.execute(query, (session_id,))
    
    def cleanup_sessions(self):
        """Remove expired sessions"""
        query = 'DELETE FROM sessions WHERE expires_at <= CURRENT_TIMESTAMP'
        self.execute(query)
