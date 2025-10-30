# -*- coding: utf-8 -*-
"""
RT-LAB routes for Python 2.6.4
"""
import json
from werkzeug.wrappers import Response
from utils.rtlab_wrapper import get_rtlab_instance


def require_login(func):
    """Decorator to require login"""
    def wrapper(request, app, *args, **kwargs):
        user = app.get_current_user(request)
        if not user:
            return json_response({'error': 'Not authenticated'}, status=401)
        return func(request, app, user, *args, **kwargs)
    return wrapper


def json_response(data, status=200):
    """Create JSON response"""
    return Response(
        json.dumps(data),
        status=status,
        mimetype='application/json'
    )


@require_login
def status(request, app, user):
    """Get RT-LAB status"""
    rtlab = get_rtlab_instance()
    status_info = rtlab.get_status()
    return json_response(status_info)


@require_login
def load_model(request, app, user, upload_id):
    """Load model from uploaded file"""
    if request.method != 'POST':
        return json_response({'error': 'Method not allowed'}, status=405)
    
    # Get upload
    upload = app.db.get_upload_by_id(upload_id)
    
    if not upload or upload['user_id'] != user['id']:
        return json_response({'error': 'Upload not found'}, status=404)
    
    # Check if validated
    if upload['validation_status'] != 'valid':
        return json_response({
            'error': 'File must be validated first'
        }, status=400)
    
    # Load model
    rtlab = get_rtlab_instance()
    success, message = rtlab.load_model(upload['filepath'])
    
    # Update database
    if success:
        app.db.update_upload_status(
            upload_id,
            'loaded',
            rtlab_status='loaded',
            rtlab_log=message
        )
    else:
        app.db.update_upload_status(
            upload_id,
            'validated',
            rtlab_status='load_failed',
            rtlab_log=message
        )
    
    return json_response({
        'success': success,
        'message': message
    })


@require_login
def build(request, app, user):
    """Build loaded model"""
    if request.method != 'POST':
        return json_response({'error': 'Method not allowed'}, status=405)
    
    rtlab = get_rtlab_instance()
    
    if not rtlab.model_loaded:
        return json_response({
            'error': 'No model loaded'
        }, status=400)
    
    success, message = rtlab.build_model()
    
    return json_response({
        'success': success,
        'message': message
    })


@require_login
def start(request, app, user):
    """Start simulation"""
    if request.method != 'POST':
        return json_response({'error': 'Method not allowed'}, status=405)
    
    rtlab = get_rtlab_instance()
    success, message = rtlab.start_simulation()
    
    return json_response({
        'success': success,
        'message': message
    })


@require_login
def stop(request, app, user):
    """Stop simulation"""
    if request.method != 'POST':
        return json_response({'error': 'Method not allowed'}, status=405)
    
    rtlab = get_rtlab_instance()
    success, message = rtlab.stop_simulation()
    
    return json_response({
        'success': success,
        'message': message
    })


@require_login
def reset(request, app, user):
    """Reset simulation"""
    if request.method != 'POST':
        return json_response({'error': 'Method not allowed'}, status=405)
    
    rtlab = get_rtlab_instance()
    success, message = rtlab.reset_simulation()
    
    return json_response({
        'success': success,
        'message': message
    })
