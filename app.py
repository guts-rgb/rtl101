# -*- coding: utf-8 -*-
"""
RT-LAB MATLAB Web Application
Python 2.6.4 Compatible
Main application entry point using Werkzeug 0.9.6
"""
import os
import sys
from datetime import datetime, timedelta

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from werkzeug.wrappers import Request, Response
from werkzeug.routing import Map, Rule
from werkzeug.exceptions import HTTPException, NotFound
from werkzeug.serving import run_simple
from jinja2 import Environment, FileSystemLoader

from config import Config
from utils.db import Database
from utils.auth_utils import generate_session_id, get_session_expiry
import routes.auth as auth
import routes.dashboard as dashboard
import routes.rtlab as rtlab


class RTLabApp(object):
    """Main application class"""
    
    def __init__(self, config):
        self.config = config
        
        # Initialize directories
        Config.init_app()
        
        # Initialize database
        self.db = Database(config.DATABASE_PATH)
        self.db.init_schema()
        
        # Initialize Jinja2 templates
        template_path = os.path.join(os.path.dirname(__file__), 'templates')
        self.jinja_env = Environment(
            loader=FileSystemLoader(template_path),
            autoescape=True
        )
        
        # URL routing map
        self.url_map = Map([
            # Auth routes
            Rule('/', endpoint='index'),
            Rule('/login', endpoint='login'),
            Rule('/logout', endpoint='logout'),
            Rule('/register', endpoint='register'),
            
            # Dashboard routes
            Rule('/dashboard', endpoint='dashboard'),
            Rule('/upload', endpoint='upload'),
            Rule('/uploads/<int:upload_id>', endpoint='view_upload'),
            Rule('/delete/<int:upload_id>', endpoint='delete_upload'),
            
            # Validation routes
            Rule('/validate/<int:upload_id>', endpoint='validate_file'),
            
            # RT-LAB routes
            Rule('/rtlab/status', endpoint='rtlab_status'),
            Rule('/rtlab/load/<int:upload_id>', endpoint='rtlab_load'),
            Rule('/rtlab/build', endpoint='rtlab_build'),
            Rule('/rtlab/start', endpoint='rtlab_start'),
            Rule('/rtlab/stop', endpoint='rtlab_stop'),
            Rule('/rtlab/reset', endpoint='rtlab_reset'),
            
            # Static files
            Rule('/static/<path:filename>', endpoint='static'),
        ])
    
    def dispatch_request(self, request):
        """Dispatch request to appropriate handler"""
        adapter = self.url_map.bind_to_environ(request.environ)
        
        try:
            endpoint, values = adapter.match()
            
            # Route to appropriate handler
            if endpoint == 'index':
                return self.index(request)
            elif endpoint == 'login':
                return auth.login(request, self)
            elif endpoint == 'logout':
                return auth.logout(request, self)
            elif endpoint == 'register':
                return auth.register(request, self)
            elif endpoint == 'dashboard':
                return dashboard.dashboard(request, self)
            elif endpoint == 'upload':
                return dashboard.upload(request, self)
            elif endpoint == 'view_upload':
                return dashboard.view_upload(request, self, values['upload_id'])
            elif endpoint == 'delete_upload':
                return dashboard.delete_upload(request, self, values['upload_id'])
            elif endpoint == 'validate_file':
                return dashboard.validate_file(request, self, values['upload_id'])
            elif endpoint == 'rtlab_status':
                return rtlab.status(request, self)
            elif endpoint == 'rtlab_load':
                return rtlab.load_model(request, self, values['upload_id'])
            elif endpoint == 'rtlab_build':
                return rtlab.build(request, self)
            elif endpoint == 'rtlab_start':
                return rtlab.start(request, self)
            elif endpoint == 'rtlab_stop':
                return rtlab.stop(request, self)
            elif endpoint == 'rtlab_reset':
                return rtlab.reset(request, self)
            elif endpoint == 'static':
                return self.serve_static(values['filename'])
            else:
                raise NotFound()
        
        except HTTPException as e:
            return e
    
    def index(self, request):
        """Index page - redirect to dashboard or login"""
        user = self.get_current_user(request)
        if user:
            return Response('', status=302, headers={'Location': '/dashboard'})
        else:
            return Response('', status=302, headers={'Location': '/login'})
    
    def serve_static(self, filename):
        """Serve static files"""
        from werkzeug.wsgi import SharedDataMiddleware
        static_path = os.path.join(os.path.dirname(__file__), 'static')
        filepath = os.path.join(static_path, filename)
        
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                content = f.read()
            
            # Determine content type
            content_type = 'text/plain'
            if filename.endswith('.css'):
                content_type = 'text/css'
            elif filename.endswith('.js'):
                content_type = 'application/javascript'
            elif filename.endswith('.png'):
                content_type = 'image/png'
            elif filename.endswith('.jpg') or filename.endswith('.jpeg'):
                content_type = 'image/jpeg'
            elif filename.endswith('.gif'):
                content_type = 'image/gif'
            
            return Response(content, content_type=content_type)
        else:
            raise NotFound()
    
    def wsgi_app(self, environ, start_response):
        """WSGI application"""
        request = Request(environ)
        response = self.dispatch_request(request)
        return response(environ, start_response)
    
    def __call__(self, environ, start_response):
        """Make the app callable"""
        return self.wsgi_app(environ, start_response)
    
    def render_template(self, template_name, **context):
        """Render a template"""
        template = self.jinja_env.get_template(template_name)
        return Response(template.render(context), mimetype='text/html')
    
    def get_current_user(self, request):
        """Get current logged-in user from session"""
        session_id = request.cookies.get('session_id')
        if not session_id:
            return None
        
        session = self.db.get_session(session_id)
        if session:
            return {
                'id': session['user_id'],
                'username': session['username'],
                'email': session['email']
            }
        return None
    
    def create_session(self, user_id):
        """Create a new session"""
        session_id = generate_session_id()
        expires_at = get_session_expiry(hours=1)
        self.db.create_session(session_id, user_id, expires_at)
        return session_id


def create_app():
    """Application factory"""
    config = Config()
    app = RTLabApp(config)
    return app


if __name__ == '__main__':
    print("=" * 60)
    print("RT-LAB MATLAB Web Application")
    print("Python Version: %s" % sys.version)
    print("=" * 60)
    
    app = create_app()
    
    # Create default admin user if database is empty
    users = app.db.fetchall('SELECT * FROM users')
    if not users:
        from utils.auth_utils import generate_password_hash
        app.db.create_user(
            'admin',
            'admin@localhost',
            generate_password_hash('admin123')
        )
        print("Created default admin user: admin / admin123")
    
    print("\nStarting server on http://%s:%s" % (Config.HOST, Config.PORT))
    print("Press Ctrl+C to stop\n")
    
    run_simple(
        Config.HOST,
        Config.PORT,
        app,
        use_debugger=Config.DEBUG,
        use_reloader=Config.DEBUG
    )
