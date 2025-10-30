# -*- coding: utf-8 -*-
"""
Configuration settings for RT-LAB MATLAB Web Application
Python 2.6.4 Compatible
"""
import os

class Config(object):
    """Base configuration"""
    
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'change-this-secret-key-in-production-2025'
    
    # Application settings
    APP_NAME = 'RT-LAB MATLAB Web App'
    APP_VERSION = '1.0.0'
    
    # Server settings
    HOST = '0.0.0.0'  # Listen on all interfaces
    PORT = 5000
    DEBUG = True
    
    # File upload settings
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
    RESULTS_FOLDER = os.path.join(os.path.dirname(__file__), 'results')
    INSTANCE_FOLDER = os.path.join(os.path.dirname(__file__), 'instance')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = set(['m'])
    
    # Database settings
    DATABASE_PATH = os.path.join(INSTANCE_FOLDER, 'app.db')
    
    # Session settings
    SESSION_COOKIE_NAME = 'rtlab_session'
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour in seconds
    
    # RT-LAB settings
    RTLAB_VERSION = 'v11.0.8.13'
    RTLAB_POSSIBLE_PATHS = [
        r'C:\OPAL-RT\RT-LABv11',
        r'C:\OPAL-RT\RT-LAB v11',
        r'C:\OPAL-RT\RT-LAB\v11',
        r'C:\Program Files\OPAL-RT Technologies\RT-LAB v11',
        r'C:\Program Files (x86)\OPAL-RT Technologies\RT-LAB v11',
    ]
    
    # MATLAB settings
    MATLAB_VERSION = 'R2012b'
    MATLAB_POSSIBLE_PATHS = [
        r'C:\Program Files\MATLAB\R2012b',
        r'C:\Program Files (x86)\MATLAB\R2012b',
    ]
    
    # Validation settings
    MATLAB_FILE_MAX_SIZE = 10 * 1024 * 1024  # 10MB
    MATLAB_TIMEOUT = 300  # 5 minutes timeout for operations
    
    # Logging
    LOG_FOLDER = os.path.join(os.path.dirname(__file__), 'logs')
    LOG_LEVEL = 'INFO'
    
    @staticmethod
    def init_app():
        """Initialize application directories"""
        dirs = [
            Config.UPLOAD_FOLDER,
            Config.RESULTS_FOLDER,
            Config.INSTANCE_FOLDER,
            Config.LOG_FOLDER,
        ]
        for directory in dirs:
            if not os.path.exists(directory):
                os.makedirs(directory)
