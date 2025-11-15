import uuid
from datetime import datetime
import re
import storage
import pytz


IST = pytz.timezone('Asia/Kolkata')


def create_event(name, date, time, note, address, created_by):
    """
    Create a new event with validation.
    Returns event dict on success, None on validation failure.
    """
    # Validate inputs
    if not validate_event_date(date):
        return None
    
    if not validate_time_format(time):
        return None
    
    if len(note) > 500:
        return None
    
    if len(address) > 250:
        return None
    
    # Create event
    now = datetime.now(IST).isoformat()
    event = {
        'id': str(uuid.uuid4()),
        'name': name,
        'date': date,
        'time': time,
        'note': note,
        'address': address,
        'created_by': created_by,
        'created_at': now,
        'updated_at': now
    }
    
    # Save event
    events = storage.get_events()
    events.append(event)
    
    if storage.save_events(events):
        return event
    
    return None


def validate_event_date(date_str):
    """
    Validate that the date is not from the previous calendar month.
    Returns True if valid, False otherwise.
    """
    try:
        event_date = datetime.strptime(date_str, '%Y-%m-%d')
        now = datetime.now(IST)
        
        # Calculate previous month
        if now.month == 1:
            prev_month = 12
            prev_year = now.year - 1
        else:
            prev_month = now.month - 1
            prev_year = now.year
        
        # Check if event is in previous month
        if event_date.year == prev_year and event_date.month == prev_month:
            return False
        
        # Check if event is before previous month
        if event_date.year < prev_year:
            return False
        if event_date.year == prev_year and event_date.month < prev_month:
            return False
        
        return True
    except ValueError:
        return False


def validate_time_format(time_str):
    """
    Validate 12-hour time format with AM/PM.
    Returns True if valid, False otherwise.
    """
    pattern = r'^(0?[1-9]|1[0-2]):[0-5][0-9]\s?(AM|PM|am|pm)$'
    return bool(re.match(pattern, time_str))


def get_all_events():
    """Get all events from storage."""
    return storage.get_events()


def get_event_by_id(event_id):
    """Get a specific event by ID. Returns event dict or None."""
    events = storage.get_events()
    for event in events:
        if event['id'] == event_id:
            return event
    return None


def update_event(event_id, data):
    """
    Update an existing event with validation.
    Returns True on success, False on failure.
    """
    # Validate inputs
    if 'date' in data and not validate_event_date(data['date']):
        return False
    
    if 'time' in data and not validate_time_format(data['time']):
        return False
    
    if 'note' in data and len(data['note']) > 500:
        return False
    
    if 'address' in data and len(data['address']) > 250:
        return False
    
    # Update event
    events = storage.get_events()
    for event in events:
        if event['id'] == event_id:
            event.update(data)
            event['updated_at'] = datetime.now(IST).isoformat()
            return storage.save_events(events)
    
    return False


def delete_event(event_id):
    """Delete an event by ID. Returns True on success, False on failure."""
    events = storage.get_events()
    events = [e for e in events if e['id'] != event_id]
    return storage.save_events(events)


def search_events(query):
    """Search events by text matching in name, note, and address."""
    events = storage.get_events()
    query_lower = query.lower()
    
    return [
        e for e in events
        if query_lower in e['name'].lower()
        or query_lower in e.get('note', '').lower()
        or query_lower in e.get('address', '').lower()
    ]


def filter_events_by_date_range(start_date, end_date):
    """Filter events within a date range."""
    events = storage.get_events()
    
    try:
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        return [
            e for e in events
            if start <= datetime.strptime(e['date'], '%Y-%m-%d') <= end
        ]
    except ValueError:
        return events


def get_events_by_date(date_str):
    """Get all events for a specific date."""
    events = storage.get_events()
    return [e for e in events if e['date'] == date_str]
