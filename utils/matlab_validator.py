# -*- coding: utf-8 -*-
"""
MATLAB .m File Validator for Python 2.6.4
Validates syntax and checks for RT-LAB compatibility
"""
import re
import os


class MATLABValidator(object):
    """Validates MATLAB .m files"""
    
    # RT-LAB v11 common functions
    RTLAB_FUNCTIONS = [
        'OP_LOAD_MODEL',
        'OP_BUILD_MODEL', 
        'OP_START_SIMULATION',
        'OP_STOP_SIMULATION',
        'OP_RESET_SIMULATION',
        'OP_GET_SIGNAL',
        'OP_SET_PARAMETER',
        'OpalGetParameterValue',
        'OpalSetParameterValue',
        'OpalGetSignalControl',
        'OpalSetSignalControl',
        'OpalConnect',
        'OpalDisconnect',
        'OpalLoadModel',
        'OpalCompile',
        'OpalExecute',
        'OpalPause',
        'OpalReset',
    ]
    
    # Common MATLAB syntax errors to check
    COMMON_ERRORS = {
        'unmatched_end': r'\bend\b(?!\s*(if|for|while|function|switch|try))',
        'unmatched_paren': r'[^(]*\)',
        'invalid_var': r'^\d+\w+',
    }
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.errors = []
        self.warnings = []
        self.rtlab_functions_found = []
        self.line_count = 0
        
    def validate(self):
        """
        Validate MATLAB file
        Returns: (is_valid, errors, warnings, info)
        """
        if not os.path.exists(self.filepath):
            self.errors.append("File does not exist")
            return False, self.errors, self.warnings, {}
        
        if not self.filepath.endswith('.m'):
            self.errors.append("File must have .m extension")
            return False, self.errors, self.warnings, {}
        
        # Read file content
        try:
            with open(self.filepath, 'r') as f:
                content = f.read()
                lines = content.split('\n')
                self.line_count = len(lines)
        except Exception as e:
            self.errors.append("Cannot read file: %s" % str(e))
            return False, self.errors, self.warnings, {}
        
        # Perform validation checks
        self._check_encoding(content)
        self._check_syntax(lines)
        self._check_rtlab_functions(content)
        self._check_common_issues(lines)
        
        # Compile info
        info = {
            'line_count': self.line_count,
            'rtlab_functions': self.rtlab_functions_found,
            'has_rtlab': len(self.rtlab_functions_found) > 0
        }
        
        is_valid = len(self.errors) == 0
        return is_valid, self.errors, self.warnings, info
    
    def _check_encoding(self, content):
        """Check for encoding issues"""
        try:
            # Try to decode as ASCII
            content.decode('ascii')
        except:
            self.warnings.append("File contains non-ASCII characters, may cause issues")
    
    def _check_syntax(self, lines):
        """Basic syntax checking"""
        function_count = 0
        end_count = 0
        paren_balance = 0
        bracket_balance = 0
        brace_balance = 0
        
        for line_num, line in enumerate(lines, 1):
            stripped = line.strip()
            
            # Skip comments
            if stripped.startswith('%'):
                continue
            
            # Check for function definitions
            if re.match(r'^\s*function\s+', line):
                function_count += 1
            
            # Check for end statements
            if re.match(r'^\s*end\s*($|%)', line):
                end_count += 1
            
            # Check parentheses balance
            paren_balance += line.count('(') - line.count(')')
            bracket_balance += line.count('[') - line.count(']')
            brace_balance += line.count('{') - line.count('}')
            
            # Check for common syntax errors
            if re.search(r'[^=!<>]=(?!=)', line):  # Assignment in condition
                if 'if ' in line or 'while ' in line:
                    self.warnings.append("Line %d: Possible assignment in condition" % line_num)
            
            # Check for very long lines
            if len(line) > 200:
                self.warnings.append("Line %d: Very long line (%d chars)" % (line_num, len(line)))
        
        # Check balances
        if paren_balance != 0:
            self.errors.append("Unmatched parentheses (balance: %d)" % paren_balance)
        
        if bracket_balance != 0:
            self.errors.append("Unmatched brackets (balance: %d)" % bracket_balance)
        
        if brace_balance != 0:
            self.errors.append("Unmatched braces (balance: %d)" % brace_balance)
    
    def _check_rtlab_functions(self, content):
        """Check for RT-LAB function usage"""
        for func in self.RTLAB_FUNCTIONS:
            if func in content:
                self.rtlab_functions_found.append(func)
        
        if len(self.rtlab_functions_found) > 0:
            # File uses RT-LAB functions
            pass
        else:
            self.warnings.append("No RT-LAB functions detected - may not work with RT-LAB")
    
    def _check_common_issues(self, lines):
        """Check for common issues"""
        has_clear = False
        has_clc = False
        
        for line_num, line in enumerate(lines, 1):
            stripped = line.strip()
            
            # Check for clear/clc at start (sometimes problematic)
            if line_num < 5:
                if 'clear all' in stripped or 'clear;' in stripped:
                    has_clear = True
                if 'clc' in stripped:
                    has_clc = True
            
            # Check for potentially undefined variables
            # This is very basic - full static analysis would require MATLAB
            
            # Check for path manipulation
            if 'addpath' in stripped or 'rmpath' in stripped:
                self.warnings.append("Line %d: Path manipulation detected" % line_num)
            
            # Check for file I/O that might fail
            if any(x in stripped for x in ['fopen', 'load', 'save']):
                self.warnings.append("Line %d: File I/O operation - ensure paths are valid" % line_num)
        
        if has_clear:
            self.warnings.append("Uses 'clear' - may clear RT-LAB workspace")
        if has_clc:
            # clc is usually fine
            pass


def validate_matlab_file(filepath):
    """
    Convenience function to validate a MATLAB file
    Returns: (is_valid, errors, warnings, info)
    """
    validator = MATLABValidator(filepath)
    return validator.validate()
