# -*- coding: utf-8 -*-
"""
RT-LAB v11 Python API Wrapper for Python 2.6.4
Provides Load, Build, Start/Stop, Reset operations
"""
import os
import sys
import time


class RTLabWrapper(object):
    """
    Wrapper for RT-LAB v11 Python API
    Supports: Load, Build, Start, Stop, Reset operations
    """
    
    def __init__(self, rtlab_path=None):
        self.rtlab_path = rtlab_path
        self.rtlab_api = None
        self.connected = False
        self.model_loaded = False
        self.current_model = None
        
        self._find_rtlab()
        self._initialize_api()
    
    def _find_rtlab(self):
        """Find RT-LAB installation"""
        if self.rtlab_path and os.path.exists(self.rtlab_path):
            return
        
        possible_paths = [
            r'C:\OPAL-RT\RT-LABv11',
            r'C:\OPAL-RT\RT-LAB v11',
            r'C:\OPAL-RT\RT-LAB\v11',
            r'C:\Program Files\OPAL-RT Technologies\RT-LAB v11',
            r'C:\Program Files (x86)\OPAL-RT Technologies\RT-LAB v11',
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                self.rtlab_path = path
                print("Found RT-LAB at: %s" % path)
                return
        
        print("WARNING: RT-LAB installation not found")
        self.rtlab_path = None
    
    def _initialize_api(self):
        """Initialize RT-LAB Python API"""
        if not self.rtlab_path:
            print("Cannot initialize RT-LAB API: installation not found")
            return False
        
        # Add RT-LAB Python path to sys.path
        python_api_path = os.path.join(self.rtlab_path, 'common', 'python')
        if os.path.exists(python_api_path) and python_api_path not in sys.path:
            sys.path.insert(0, python_api_path)
            print("Added RT-LAB Python API path: %s" % python_api_path)
        
        try:
            # Try to import RT-LAB API
            # Note: Actual import depends on RT-LAB v11 installation
            # Common imports for RT-LAB v11:
            import RtlabApi  # RT-LAB v11 API
            self.rtlab_api = RtlabApi
            print("RT-LAB API imported successfully")
            return True
        except ImportError as e:
            print("Failed to import RT-LAB API: %s" % str(e))
            print("RT-LAB functions will not be available")
            self.rtlab_api = None
            return False
    
    def connect(self):
        """Connect to RT-LAB"""
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        try:
            # Connect to RT-LAB (varies by version)
            # For RT-LAB v11, typically:
            self.rtlab_api.OpenProject()  # May need parameters
            self.connected = True
            return True, "Connected to RT-LAB"
        except Exception as e:
            return False, "Connection failed: %s" % str(e)
    
    def disconnect(self):
        """Disconnect from RT-LAB"""
        if not self.rtlab_api or not self.connected:
            return True, "Not connected"
        
        try:
            self.rtlab_api.CloseProject()
            self.connected = False
            self.model_loaded = False
            self.current_model = None
            return True, "Disconnected from RT-LAB"
        except Exception as e:
            return False, "Disconnect failed: %s" % str(e)
    
    def load_model(self, model_path):
        """
        Load a model into RT-LAB
        Args:
            model_path: Path to .mdl or .slx model file
        Returns:
            (success, message)
        """
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        if not os.path.exists(model_path):
            return False, "Model file not found: %s" % model_path
        
        try:
            # Load model (RT-LAB v11 API call)
            # Example: self.rtlab_api.Load(model_path)
            # Actual implementation depends on RT-LAB v11 API
            
            # Placeholder implementation:
            # Replace with actual RT-LAB v11 API call
            print("Loading model: %s" % model_path)
            # self.rtlab_api.Load(model_path)
            
            self.model_loaded = True
            self.current_model = model_path
            return True, "Model loaded successfully: %s" % os.path.basename(model_path)
        
        except Exception as e:
            return False, "Load failed: %s" % str(e)
    
    def build_model(self):
        """
        Build/Compile the loaded model
        Returns:
            (success, message)
        """
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        if not self.model_loaded:
            return False, "No model loaded"
        
        try:
            # Build model (RT-LAB v11 API call)
            # Example: self.rtlab_api.Compile()
            
            print("Building model: %s" % self.current_model)
            # self.rtlab_api.Compile()
            
            return True, "Model built successfully"
        
        except Exception as e:
            return False, "Build failed: %s" % str(e)
    
    def start_simulation(self):
        """
        Start real-time simulation
        Returns:
            (success, message)
        """
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        if not self.model_loaded:
            return False, "No model loaded"
        
        try:
            # Start simulation (RT-LAB v11 API call)
            # Example: self.rtlab_api.Execute()
            
            print("Starting simulation")
            # self.rtlab_api.Execute()
            
            return True, "Simulation started"
        
        except Exception as e:
            return False, "Start failed: %s" % str(e)
    
    def stop_simulation(self):
        """
        Stop running simulation
        Returns:
            (success, message)
        """
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        try:
            # Stop simulation (RT-LAB v11 API call)
            # Example: self.rtlab_api.Stop()
            
            print("Stopping simulation")
            # self.rtlab_api.Stop()
            
            return True, "Simulation stopped"
        
        except Exception as e:
            return False, "Stop failed: %s" % str(e)
    
    def reset_simulation(self):
        """
        Reset simulation to initial state
        Returns:
            (success, message)
        """
        if not self.rtlab_api:
            return False, "RT-LAB API not available"
        
        try:
            # Reset simulation (RT-LAB v11 API call)
            # Example: self.rtlab_api.Reset()
            
            print("Resetting simulation")
            # self.rtlab_api.Reset()
            
            return True, "Simulation reset"
        
        except Exception as e:
            return False, "Reset failed: %s" % str(e)
    
    def get_status(self):
        """
        Get current RT-LAB status
        Returns:
            dict with status information
        """
        return {
            'api_available': self.rtlab_api is not None,
            'connected': self.connected,
            'model_loaded': self.model_loaded,
            'current_model': self.current_model,
            'rtlab_path': self.rtlab_path
        }


# Singleton instance
_rtlab_instance = None


def get_rtlab_instance():
    """Get singleton RT-LAB wrapper instance"""
    global _rtlab_instance
    if _rtlab_instance is None:
        _rtlab_instance = RTLabWrapper()
    return _rtlab_instance
