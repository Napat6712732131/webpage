#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path


def activate_virtual_environment():
    """Activate virtual environment if it exists."""
    venv_path = Path(__file__).parent / 'venv'
    
    if venv_path.exists():
        if os.name == 'nt':  # Windows
            activate_script = venv_path / 'Scripts' / 'activate_this.py'
        else:  # Unix/Linux/Mac
            activate_script = venv_path / 'bin' / 'activate_this.py'
        
        if activate_script.exists():
            with open(activate_script) as f:
                exec(f.read(), {'__file__': str(activate_script)})
            print(f"Virtual environment activated: {venv_path}")
        else:
            print(f"Warning: Virtual environment found but activate script not found at {activate_script}")
    else:
        print(f"Warning: Virtual environment not found at {venv_path}")


def main():
    """Run administrative tasks."""
    # Activate virtual environment first
    activate_virtual_environment()
    
    # Set Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bootstrap_5_webapp.settings_dev')
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main() 