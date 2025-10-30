# -*- coding: utf-8 -*-
"""
Dashboard routes for Python 2.6.4
"""
import os
from datetime import datetime
from werkzeug.wrappers import Response
from werkzeug.utils import secure_filename
from utils.auth_utils import sanitize_filename
from utils.matlab_validator import validate_matlab_file


def require_login(func):
    """Decorator to require login"""
    def wrapper(request, app, *args, **kwargs):
        user = app.get_current_user(request)
        if not user:
            return Response('', status=302, headers={'Location': '/login'})
        return func(request, app, user, *args, **kwargs)
    return wrapper


@require_login
def dashboard(request, app, user):
    """Main dashboard"""
    # Get user's uploads
    uploads = app.db.get_uploads_by_user(user['id'], limit=20)
    
    # Calculate statistics
    total = len(uploads)
    validated = sum(1 for u in uploads if u['validation_status'] == 'valid')
    errors = sum(1 for u in uploads if u['validation_status'] == 'invalid')
    pending = sum(1 for u in uploads if not u['validation_status'])
    
    stats = {
        'total': total,
        'validated': validated,
        'errors': errors,
        'pending': pending
    }
    
    return app.render_template('dashboard.html',
        user=user,
        uploads=uploads,
        stats=stats
    )


@require_login
def upload(request, app, user):
    """File upload page"""
    if request.method == 'POST':
        # Check if file is in request
        if 'file' not in request.files:
            return app.render_template('upload.html',
                user=user,
                error='No file selected'
            )
        
        file = request.files['file']
        
        if file.filename == '':
            return app.render_template('upload.html',
                user=user,
                error='No file selected'
            )
        
        # Check file extension
        if not file.filename.endswith('.m'):
            return app.render_template('upload.html',
                user=user,
                error='Only .m files are allowed'
            )
        
        # Sanitize filename
        filename = sanitize_filename(secure_filename(file.filename))
        
        # Create user upload directory
        user_upload_dir = os.path.join(app.config.UPLOAD_FOLDER, str(user['id']))
        if not os.path.exists(user_upload_dir):
            os.makedirs(user_upload_dir)
        
        # Add timestamp to filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        name, ext = os.path.splitext(filename)
        unique_filename = '%s_%s%s' % (name, timestamp, ext)
        
        filepath = os.path.join(user_upload_dir, unique_filename)
        
        try:
            # Save file
            file.save(filepath)
            
            # Create database record
            upload_id = app.db.create_upload(user['id'], filename, filepath)
            
            # Redirect to validation
            return Response('', status=302,
                headers={'Location': '/validate/%d' % upload_id})
        
        except Exception as e:
            return app.render_template('upload.html',
                user=user,
                error='Upload failed: %s' % str(e)
            )
    
    return app.render_template('upload.html', user=user)


@require_login
def view_upload(request, app, user, upload_id):
    """View upload details"""
    upload = app.db.get_upload_by_id(upload_id)
    
    if not upload or upload['user_id'] != user['id']:
        return Response('Not found', status=404)
    
    return app.render_template('view_upload.html',
        user=user,
        upload=upload
    )


@require_login
def delete_upload(request, app, user, upload_id):
    """Delete an upload"""
    if request.method != 'POST':
        return Response('Method not allowed', status=405)
    
    upload = app.db.get_upload_by_id(upload_id)
    
    if not upload or upload['user_id'] != user['id']:
        return Response('Not found', status=404)
    
    # Delete file
    try:
        if os.path.exists(upload['filepath']):
            os.remove(upload['filepath'])
    except:
        pass
    
    # Delete from database
    app.db.execute('DELETE FROM uploads WHERE id = ?', (upload_id,))
    
    return Response('', status=302, headers={'Location': '/dashboard'})


@require_login
def validate_file(request, app, user, upload_id):
    """Validate MATLAB file"""
    upload = app.db.get_upload_by_id(upload_id)
    
    if not upload or upload['user_id'] != user['id']:
        return Response('Not found', status=404)
    
    # Run validation
    is_valid, errors, warnings, info = validate_matlab_file(upload['filepath'])
    
    # Update database
    if is_valid:
        app.db.update_upload_status(
            upload_id,
            'validated',
            validation_status='valid',
            validation_errors=None
        )
    else:
        error_text = '\n'.join(errors)
        app.db.update_upload_status(
            upload_id,
            'uploaded',
            validation_status='invalid',
            validation_errors=error_text
        )
    
    # Re-fetch updated upload
    upload = app.db.get_upload_by_id(upload_id)
    
    return app.render_template('validate.html',
        user=user,
        upload=upload,
        is_valid=is_valid,
        errors=errors,
        warnings=warnings,
        info=info
    )
