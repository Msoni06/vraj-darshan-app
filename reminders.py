from datetime import datetime, timedelta
import pytz
import storage
import settings as settings_module


IST = pytz.timezone('Asia/Kolkata')


def check_reminders():
    """
    Check for upcoming events and send reminders.
    Called by APScheduler every minute.
    """
    try:
        events = storage.get_events()
        users = storage.get_users()
        
        for user in users:
            username = user['username']
            user_settings = settings_module.get_user_settings(username)
            
            # Skip if notifications disabled
            if not user_settings.get('notifications_enabled', True):
                continue
            
            # Get user's reminder logs
            sent_reminders = storage.get_user_reminders(username)
            sent_event_ids = {r['event_id'] for r in sent_reminders}
            
            # Check each event
            for event in events:
                # Skip if already sent
                if event['id'] in sent_event_ids:
                    continue
                
                # Check if reminder should be sent
                if should_send_reminder(event, user_settings):
                    send_notification(event, username)
                    log_reminder(username, event['id'])
    
    except Exception as e:
        print(f"Error in check_reminders: {e}")


def should_send_reminder(event, user_settings):
    """
    Check if a reminder should be sent for an event.
    Returns True if event is within lead time.
    """
    try:
        # Parse event date and time
        event_datetime_str = f"{event['date']} {event['time']}"
        
        # Convert 12-hour format to 24-hour for parsing
        time_str = event['time'].strip()
        
        # Parse the time
        try:
            event_dt = datetime.strptime(event_datetime_str, '%Y-%m-%d %I:%M %p')
        except ValueError:
            try:
                event_dt = datetime.strptime(event_datetime_str, '%Y-%m-%d %I:%M%p')
            except ValueError:
                return False
        
        # Make timezone aware
        event_dt = IST.localize(event_dt)
        
        # Get current time in IST
        now = datetime.now(IST)
        
        # Get lead time from settings (in hours)
        lead_time_hours = user_settings.get('reminder_lead_time', 24)
        lead_time = timedelta(hours=lead_time_hours)
        
        # Check if event is within lead time window
        time_until_event = event_dt - now
        
        # Send reminder if event is within lead time and hasn't passed
        if timedelta(0) < time_until_event <= lead_time:
            return True
        
        return False
    
    except Exception as e:
        print(f"Error in should_send_reminder: {e}")
        return False


def send_notification(event, username):
    """
    Prepare notification data for frontend.
    Actual notification is sent via browser API or toast.
    """
    # This function prepares the data; actual sending happens in frontend
    # The frontend polls /api/reminders to get pending notifications
    pass


def log_reminder(username, event_id):
    """Log that a reminder was sent for an event."""
    reminders = storage.get_user_reminders(username)
    
    reminder_log = {
        'event_id': event_id,
        'sent_at': datetime.now(IST).isoformat(),
        'method': 'pending',  # Will be updated by frontend
        'status': 'sent'
    }
    
    reminders.append(reminder_log)
    storage.save_user_reminders(username, reminders)


def get_pending_reminders(username):
    """
    Get events that need reminders for a user.
    Used by the API endpoint.
    """
    user_settings = settings_module.get_user_settings(username)
    
    if not user_settings.get('notifications_enabled', True):
        return []
    
    events = storage.get_events()
    sent_reminders = storage.get_user_reminders(username)
    sent_event_ids = {r['event_id'] for r in sent_reminders}
    
    pending = []
    for event in events:
        if event['id'] not in sent_event_ids:
            if should_send_reminder(event, user_settings):
                pending.append(event)
    
    return pending
