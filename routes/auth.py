# -*- coding: utf-8 -*-
"""
Authentication routes for Python 2.6.4
"""
from werkzeug.wrappers import Response
from utils.auth_utils import generate_password_hash, check_password_hash
import re


def is_valid_email(email):
    """Simple email validation"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def login(request, app):
    """Login page"""
    # Check if already logged in
    user = app.get_current_user(request)
    if user:
        return Response('', status=302, headers={'Location': '/dashboard'})
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            return app.render_template('login.html', 
                error='Please enter both username and password')
        
        # Get user from database
        user = app.db.get_user_by_username(username)
        
        if user and check_password_hash(user['password_hash'], password):
            # Create session
            session_id = app.create_session(user['id'])
            
            # Set cookie and redirect
            response = Response('', status=302, headers={'Location': '/dashboard'})
            response.set_cookie('session_id', session_id, max_age=3600)
            return response
        else:
            return app.render_template('login.html',
                error='Invalid username or password')
    
    return app.render_template('login.html')


def register(request, app):
    """Registration page"""
    # Check if already logged in
    user = app.get_current_user(request)
    if user:
        return Response('', status=302, headers={'Location': '/dashboard'})
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')
        
        # Validation
        errors = []
        
        if not username or not email or not password or not confirm:
            errors.append('All fields are required')
        
        if len(username) < 3:
            errors.append('Username must be at least 3 characters')
        
        if not is_valid_email(email):
            errors.append('Invalid email address')
        
        if len(password) < 6:
            errors.append('Password must be at least 6 characters')
        
        if password != confirm:
            errors.append('Passwords do not match')
        
        # Check if user exists
        if not errors:
            existing = app.db.get_user_by_username(username)
            if existing:
                errors.append('Username already exists')
        
        if errors:
            return app.render_template('register.html', errors=errors)
        
        # Create user
        password_hash = generate_password_hash(password)
        success = app.db.create_user(username, email, password_hash)
        
        if success:
            return app.render_template('login.html',
                success='Registration successful! Please log in.')
        else:
            return app.render_template('register.html',
                errors=['Registration failed. Please try again.'])
    
    return app.render_template('register.html')


def logout(request, app):
    """Logout"""
    session_id = request.cookies.get('session_id')
    if session_id:
        app.db.delete_session(session_id)
    
    response = Response('', status=302, headers={'Location': '/login'})
    response.set_cookie('session_id', '', max_age=0)
    return response
