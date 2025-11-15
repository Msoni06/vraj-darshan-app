import storage
from auth import hash_password


DEFAULT_SETTINGS = {
    'theme': 'light',
    'notifications_enabled': True,
    'reminder_lead_time': 24,
    'language': 'en'
}


def get_user_settings(username):
    """Get settings for a specific user."""
    users = storage.get_users()
    
    for user in users:
        if user['username'] == username:
            return user.get('settings', DEFAULT_SETTINGS.copy())
    
    return DEFAULT_SETTINGS.copy()


def update_user_settings(username, settings):
    """Update settings for a specific user. Returns True on success."""
    users = storage.get_users()
    
    for user in users:
        if user['username'] == username:
            if 'settings' not in user:
                user['settings'] = DEFAULT_SETTINGS.copy()
            user['settings'].update(settings)
            return storage.save_users(users)
    
    return False


def update_user_profile(username, new_data):
    """
    Update user profile (username and/or password).
    Returns True on success, False on failure.
    """
    users = storage.get_users()
    
    for user in users:
        if user['username'] == username:
            # Update username if provided and not duplicate
            if 'new_username' in new_data and new_data['new_username'] != username:
                # Check for duplicate
                if any(u['username'] == new_data['new_username'] for u in users):
                    return False
                user['username'] = new_data['new_username']
            
            # Update password if provided
            if 'new_password' in new_data:
                user['password_hash'] = hash_password(new_data['new_password'])
            
            return storage.save_users(users)
    
    return False


def get_all_users():
    """Get list of all usernames (without passwords)."""
    users = storage.get_users()
    return [user['username'] for user in users]
