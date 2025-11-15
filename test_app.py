"""
Simple test script to verify Vraj Darshan application setup
Run this before starting the application to check if everything is configured correctly
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    try:
        import flask
        print("✓ Flask installed")
    except ImportError:
        print("✗ Flask not installed. Run: pip install Flask")
        return False
    
    try:
        import flask_login
        print("✓ Flask-Login installed")
    except ImportError:
        print("✗ Flask-Login not installed. Run: pip install Flask-Login")
        return False
    
    try:
        import apscheduler
        print("✓ APScheduler installed")
    except ImportError:
        print("✗ APScheduler not installed. Run: pip install APScheduler")
        return False
    
    try:
        import pytz
        print("✓ pytz installed")
    except ImportError:
        print("✗ pytz not installed. Run: pip install pytz")
        return False
    
    try:
        import werkzeug
        print("✓ Werkzeug installed")
    except ImportError:
        print("✗ Werkzeug not installed. Run: pip install Werkzeug")
        return False
    
    return True

def test_modules():
    """Test if application modules can be imported"""
    print("\nTesting application modules...")
    try:
        import storage
        print("✓ storage.py loaded")
    except Exception as e:
        print(f"✗ Error loading storage.py: {e}")
        return False
    
    try:
        import auth
        print("✓ auth.py loaded")
    except Exception as e:
        print(f"✗ Error loading auth.py: {e}")
        return False
    
    try:
        import events
        print("✓ events.py loaded")
    except Exception as e:
        print(f"✗ Error loading events.py: {e}")
        return False
    
    try:
        import settings
        print("✓ settings.py loaded")
    except Exception as e:
        print(f"✗ Error loading settings.py: {e}")
        return False
    
    try:
        import reminders
        print("✓ reminders.py loaded")
    except Exception as e:
        print(f"✗ Error loading reminders.py: {e}")
        return False
    
    return True

def test_directories():
    """Test if required directories exist"""
    print("\nTesting directory structure...")
    
    required_dirs = ['templates', 'static', 'static/css', 'static/js']
    all_exist = True
    
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path}/ exists")
        else:
            print(f"✗ {dir_path}/ not found")
            all_exist = False
    
    return all_exist

def test_files():
    """Test if required files exist"""
    print("\nTesting required files...")
    
    required_files = [
        'app.py',
        'auth.py',
        'events.py',
        'reminders.py',
        'settings.py',
        'storage.py',
        'routes.py',
        'requirements.txt',
        'templates/base.html',
        'templates/home.html',
        'templates/login.html',
        'templates/register.html',
        'templates/book_event.html',
        'templates/events.html',
        'templates/calendar.html',
        'templates/settings.html',
        'static/css/style.css',
        'static/js/main.js',
        'static/js/events.js',
        'static/js/calendar.js',
        'static/js/notifications.js'
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} not found")
            all_exist = False
    
    return all_exist

def main():
    """Run all tests"""
    print("=" * 60)
    print("Vraj Darshan Application Setup Test")
    print("=" * 60)
    
    results = []
    
    # Test imports
    results.append(("Dependencies", test_imports()))
    
    # Test modules
    results.append(("Application Modules", test_modules()))
    
    # Test directories
    results.append(("Directory Structure", test_directories()))
    
    # Test files
    results.append(("Required Files", test_files()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    all_passed = True
    for test_name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n✓ All tests passed! You can now run the application:")
        print("  python app.py")
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        print("  Run: pip install -r requirements.txt")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
