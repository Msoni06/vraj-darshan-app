"""
Translation module for Vraj Darshan application.
Supports English and Gujarati languages.
"""

TRANSLATIONS = {
    'en': {
        # Navigation
        'app_name': 'Vraj Darshan',
        'home': 'Home',
        'book_event': 'Book Event',
        'events': 'Events',
        'calendar': 'Calendar',
        'settings': 'Settings',
        'logout': 'Logout',
        'profile': 'Profile',
        
        # Home Page
        'welcome': 'Welcome to Vraj Darshan',
        'event_management': 'Event Management System',
        'current_time': 'Current Time (IST)',
        'view_update_events': 'View & Update Events',
        
        # Book Event
        'book_new_event': 'Book New Event',
        'edit_event': 'Edit Event',
        'event_name': 'Event Name',
        'date': 'Date',
        'time': 'Time',
        'address': 'Address',
        'note': 'Note',
        'save_event': 'Save Event',
        'cancel': 'Cancel',
        'required': 'required',
        'characters': 'characters',
        'cannot_select_previous_month': 'Cannot select dates from previous month',
        'time_format_hint': '12-hour format with AM/PM',
        
        # Events List
        'all_events': 'All Events',
        'export_csv': 'Export CSV',
        'export_json': 'Export JSON',
        'search_events': 'Search events...',
        'all_events_filter': 'All Events',
        'upcoming': 'Upcoming',
        'past': 'Past',
        'clear': 'Clear',
        'edit': 'Edit',
        'delete': 'Delete',
        'created_by': 'Created by',
        'no_events': 'No events found.',
        'create_first_event': 'Create your first event!',
        'page': 'Page',
        'of': 'of',
        'previous': 'Previous',
        'next': 'Next',
        
        # Calendar
        'events_on': 'Events on',
        'close': 'Close',
        'no_events_date': 'No events on this date.',
        
        # Settings
        'language_settings': 'Language Settings',
        'application_language': 'Application Language',
        'select_language': 'Select your preferred language for the application',
        'save_language': 'Save Language',
        'notification_settings': 'Notification Settings',
        'enable_reminders': 'Enable Event Reminders',
        'reminder_lead_time': 'Reminder Lead Time',
        'hour_before': 'hour before',
        'hours_before': 'hours before',
        'save_notification_settings': 'Save Notification Settings',
        'profile_settings': 'Profile Settings',
        'username': 'Username',
        'current': 'Current',
        'new_password': 'New Password',
        'leave_blank': 'Leave blank to keep current',
        'only_change_password': 'Only fill this if you want to change your password',
        'update_profile': 'Update Profile',
        'registered_users': 'Registered Users',
        'you': 'You',
        
        # Authentication
        'sign_in': 'Sign in to your account',
        'login': 'Login',
        'register': 'Register',
        'create_account': 'Create your account',
        'password': 'Password',
        'dont_have_account': "Don't have an account?",
        'register_here': 'Register here',
        'already_have_account': 'Already have an account?',
        'login_here': 'Login here',
        
        # Messages
        'login_successful': 'Login successful!',
        'logout_successful': 'You have been logged out.',
        'registration_successful': 'Registration successful! Please log in.',
        'username_exists': 'Username already exists.',
        'invalid_credentials': 'Invalid username or password.',
        'event_created': 'Event created successfully!',
        'event_updated': 'Event updated successfully!',
        'event_deleted': 'Event deleted successfully!',
        'settings_updated': 'Settings updated successfully!',
        'profile_updated': 'Profile updated successfully!',
        'language_updated': 'Language updated successfully!',
        'failed_create_event': 'Failed to create event.',
        'failed_update_event': 'Failed to update event.',
        'failed_delete_event': 'Failed to delete event.',
        'event_not_found': 'Event not found.',
        'username_password_required': 'Username and password are required.',
        'name_date_time_required': 'Name, date, and time are required.',
        'cannot_book_previous_month': 'Cannot book events from the previous calendar month.',
        'invalid_time_format': 'Invalid time format. Use 12-hour format with AM/PM (e.g., 2:30 PM).',
        'note_max_500': 'Note must be 500 characters or less.',
        'address_max_250': 'Address must be 250 characters or less.',
        
        # Confirmation
        'confirm_delete': 'Confirm Delete',
        'are_you_sure_delete': 'Are you sure you want to delete the event',
        'cannot_be_undone': 'This action cannot be undone.',
        
        # Error Pages
        'page_not_found': 'Page Not Found',
        'page_not_found_message': "The page you're looking for doesn't exist.",
        'server_error': 'Server Error',
        'server_error_message': 'Something went wrong on our end. Please try again later.',
        'go_home': 'Go Home',
        
        # Days of week
        'sunday': 'Sun',
        'monday': 'Mon',
        'tuesday': 'Tue',
        'wednesday': 'Wed',
        'thursday': 'Thu',
        'friday': 'Fri',
        'saturday': 'Sat',
        
        # Months
        'january': 'January',
        'february': 'February',
        'march': 'March',
        'april': 'April',
        'may': 'May',
        'june': 'June',
        'july': 'July',
        'august': 'August',
        'september': 'September',
        'october': 'October',
        'november': 'November',
        'december': 'December',
    },
    'gu': {
        # Navigation
        'app_name': 'વ્રજ દર્શન',
        'home': 'હોમ',
        'book_event': 'ઇવેન્ટ બુક કરો',
        'events': 'ઇવેન્ટ્સ',
        'calendar': 'કેલેન્ડર',
        'settings': 'સેટિંગ્સ',
        'logout': 'લૉગઆઉટ',
        'profile': 'પ્રોફાઇલ',
        
        # Home Page
        'welcome': 'વ્રજ દર્શનમાં આપનું સ્વાગત છે',
        'event_management': 'ઇવેન્ટ મેનેજમેન્ટ સિસ્ટમ',
        'current_time': 'વર્તમાન સમય (IST)',
        'view_update_events': 'ઇવેન્ટ્સ જુઓ અને અપડેટ કરો',
        
        # Book Event
        'book_new_event': 'નવી ઇવેન્ટ બુક કરો',
        'edit_event': 'ઇવેન્ટ સંપાદિત કરો',
        'event_name': 'ઇવેન્ટનું નામ',
        'date': 'તારીખ',
        'time': 'સમય',
        'address': 'સરનામું',
        'note': 'નોંધ',
        'save_event': 'ઇવેન્ટ સાચવો',
        'cancel': 'રદ કરો',
        'required': 'જરૂરી',
        'characters': 'અક્ષરો',
        'cannot_select_previous_month': 'પાછલા મહિનાની તારીખો પસંદ કરી શકાતી નથી',
        'time_format_hint': '12-કલાક ફોર્મેટ AM/PM સાથે',
        
        # Events List
        'all_events': 'બધી ઇવેન્ટ્સ',
        'export_csv': 'CSV એક્સપોર્ટ કરો',
        'export_json': 'JSON એક્સપોર્ટ કરો',
        'search_events': 'ઇવેન્ટ્સ શોધો...',
        'all_events_filter': 'બધી ઇવેન્ટ્સ',
        'upcoming': 'આગામી',
        'past': 'ભૂતકાળ',
        'clear': 'સાફ કરો',
        'edit': 'સંપાદિત કરો',
        'delete': 'કાઢી નાખો',
        'created_by': 'દ્વારા બનાવેલ',
        'no_events': 'કોઈ ઇવેન્ટ મળી નથી.',
        'create_first_event': 'તમારી પ્રથમ ઇવેન્ટ બનાવો!',
        'page': 'પેજ',
        'of': 'ના',
        'previous': 'પાછળ',
        'next': 'આગળ',
        
        # Calendar
        'events_on': 'ઇવેન્ટ્સ',
        'close': 'બંધ કરો',
        'no_events_date': 'આ તારીખે કોઈ ઇવેન્ટ નથી.',
        
        # Settings
        'language_settings': 'ભાષા સેટિંગ્સ',
        'application_language': 'એપ્લિકેશન ભાષા',
        'select_language': 'એપ્લિકેશન માટે તમારી પસંદગીની ભાષા પસંદ કરો',
        'save_language': 'ભાષા સાચવો',
        'notification_settings': 'નોટિફિકેશન સેટિંગ્સ',
        'enable_reminders': 'ઇવેન્ટ રિમાઇન્ડર્સ સક્ષમ કરો',
        'reminder_lead_time': 'રિમાઇન્ડર લીડ ટાઇમ',
        'hour_before': 'કલાક પહેલાં',
        'hours_before': 'કલાક પહેલાં',
        'save_notification_settings': 'નોટિફિકેશન સેટિંગ્સ સાચવો',
        'profile_settings': 'પ્રોફાઇલ સેટિંગ્સ',
        'username': 'વપરાશકર્તા નામ',
        'current': 'વર્તમાન',
        'new_password': 'નવો પાસવર્ડ',
        'leave_blank': 'વર્તમાન રાખવા માટે ખાલી છોડો',
        'only_change_password': 'જો તમે તમારો પાસવર્ડ બદલવા માંગતા હો તો જ આ ભરો',
        'update_profile': 'પ્રોફાઇલ અપડેટ કરો',
        'registered_users': 'નોંધાયેલા વપરાશકર્તાઓ',
        'you': 'તમે',
        
        # Authentication
        'sign_in': 'તમારા એકાઉન્ટમાં સાઇન ઇન કરો',
        'login': 'લૉગિન',
        'register': 'નોંધણી કરો',
        'create_account': 'તમારું એકાઉન્ટ બનાવો',
        'password': 'પાસવર્ડ',
        'dont_have_account': 'એકાઉન્ટ નથી?',
        'register_here': 'અહીં નોંધણી કરો',
        'already_have_account': 'પહેલેથી એકાઉન્ટ છે?',
        'login_here': 'અહીં લૉગિન કરો',
        
        # Messages
        'login_successful': 'લૉગિન સફળ!',
        'logout_successful': 'તમે લૉગઆઉટ થયા છો.',
        'registration_successful': 'નોંધણી સફળ! કૃપા કરીને લૉગિન કરો.',
        'username_exists': 'વપરાશકર્તા નામ પહેલેથી અસ્તિત્વમાં છે.',
        'invalid_credentials': 'અમાન્ય વપરાશકર્તા નામ અથવા પાસવર્ડ.',
        'event_created': 'ઇવેન્ટ સફળતાપૂર્વક બનાવવામાં આવી!',
        'event_updated': 'ઇવેન્ટ સફળતાપૂર્વક અપડેટ થઈ!',
        'event_deleted': 'ઇવેન્ટ સફળતાપૂર્વક કાઢી નાખવામાં આવી!',
        'settings_updated': 'સેટિંગ્સ સફળતાપૂર્વક અપડેટ થઈ!',
        'profile_updated': 'પ્રોફાઇલ સફળતાપૂર્વક અપડેટ થઈ!',
        'language_updated': 'ભાષા સફળતાપૂર્વક અપડેટ થઈ!',
        'failed_create_event': 'ઇવેન્ટ બનાવવામાં નિષ્ફળ.',
        'failed_update_event': 'ઇવેન્ટ અપડેટ કરવામાં નિષ્ફળ.',
        'failed_delete_event': 'ઇવેન્ટ કાઢી નાખવામાં નિષ્ફળ.',
        'event_not_found': 'ઇવેન્ટ મળી નથી.',
        'username_password_required': 'વપરાશકર્તા નામ અને પાસવર્ડ જરૂરી છે.',
        'name_date_time_required': 'નામ, તારીખ અને સમય જરૂરી છે.',
        'cannot_book_previous_month': 'પાછલા કેલેન્ડર મહિનાની ઇવેન્ટ્સ બુક કરી શકાતી નથી.',
        'invalid_time_format': 'અમાન્ય સમય ફોર્મેટ. AM/PM સાથે 12-કલાક ફોર્મેટનો ઉપયોગ કરો (દા.ત., 2:30 PM).',
        'note_max_500': 'નોંધ 500 અક્ષરો અથવા ઓછી હોવી જોઈએ.',
        'address_max_250': 'સરનામું 250 અક્ષરો અથવા ઓછું હોવું જોઈએ.',
        
        # Confirmation
        'confirm_delete': 'કાઢી નાખવાની પુષ્ટિ કરો',
        'are_you_sure_delete': 'શું તમે ખરેખર ઇવેન્ટ કાઢી નાખવા માંગો છો',
        'cannot_be_undone': 'આ ક્રિયા પૂર્વવત્ કરી શકાતી નથી.',
        
        # Error Pages
        'page_not_found': 'પેજ મળ્યું નથી',
        'page_not_found_message': 'તમે જે પેજ શોધી રહ્યા છો તે અસ્તિત્વમાં નથી.',
        'server_error': 'સર્વર ભૂલ',
        'server_error_message': 'અમારી બાજુથી કંઈક ખોટું થયું. કૃપા કરીને પછીથી ફરી પ્રયાસ કરો.',
        'go_home': 'હોમ પર જાઓ',
        
        # Days of week
        'sunday': 'રવિ',
        'monday': 'સોમ',
        'tuesday': 'મંગળ',
        'wednesday': 'બુધ',
        'thursday': 'ગુરુ',
        'friday': 'શુક્ર',
        'saturday': 'શનિ',
        
        # Months
        'january': 'જાન્યુઆરી',
        'february': 'ફેબ્રુઆરી',
        'march': 'માર્ચ',
        'april': 'એપ્રિલ',
        'may': 'મે',
        'june': 'જૂન',
        'july': 'જુલાઈ',
        'august': 'ઓગસ્ટ',
        'september': 'સપ્ટેમ્બર',
        'october': 'ઓક્ટોબર',
        'november': 'નવેમ્બર',
        'december': 'ડિસેમ્બર',
    }
}


def get_text(key, language='en'):
    """Get translated text for a given key and language."""
    return TRANSLATIONS.get(language, TRANSLATIONS['en']).get(key, key)


def get_all_translations(language='en'):
    """Get all translations for a given language."""
    return TRANSLATIONS.get(language, TRANSLATIONS['en'])
