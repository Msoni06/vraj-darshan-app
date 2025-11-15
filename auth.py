from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from datetime import datetime
import storage


class User(UserMixin):
    """User class compatible with Flask-Login."""
    
    def __init__(self, username, password_hash=None, settings=None, created_at=None):
        self.username = username
        self.password_hash = password_hash
        self.settings = settings or {
            'theme': 'light',
            'notifications_enabled': True,
            'reminder_lead_time': 24
        }
        self.created_at = created_at or datetime.now().isoformat()
    
    def get_id(self):
        """Return username as the unique identifier."""
        return self.username
    
    def to_dict(self):
        """Convert user to dictionary for storage."""
        return {
            'username': self.username,
            'password_hash': self.password_hash,
            'settings': self.settings,
            'created_at': self.created_at
        }


def hash_password(password):
    """Hash a password using Werkzeug."""
    return generate_password_hash(password)


def verify_password(password_hash, password):
    """Verify a password against its hash."""
    return check_password_hash(password_hash, password)


def register_user(username, password):
    """
    Register a new user with hashed password.
    Returns True on success, False if username already exists.
    """
    users = storage.get_users()
    
    # Check for duplicate username
    if any(u['username'] == username for u in users):
        return False
    
    # Create new user
    user = User(username, hash_password(password))
    users.append(user.to_dict())
    
    return storage.save_users(users)


def authenticate_user(username, password):
    """
    Authenticate a user with username and password.
    Returns User object on success, None on failure.
    """
    users = storage.get_users()
    
    for user_data in users:
        if user_data['username'] == username:
            if verify_password(user_data['password_hash'], password):
                return User(
                    username=user_data['username'],
                    password_hash=user_data['password_hash'],
                    settings=user_data.get('settings'),
                    created_at=user_data.get('created_at')
                )
    
    return None


def load_user(username):
    """
    Load a user by username for Flask-Login.
    Returns User object or None if not found.
    """
    users = storage.get_users()
    
    for user_data in users:
        if user_data['username'] == username:
            return User(
                username=user_data['username'],
                password_hash=user_data['password_hash'],
                settings=user_data.get('settings'),
                created_at=user_data.get('created_at')
            )
    
    return None
