# Vraj Darshan - Event Management System

A multi-user web application for managing events with calendar visualization and automated reminders.

## Features

- **Multi-User Authentication**: Secure user registration and login with hashed passwords
- **Event Management**: Create, view, edit, and delete events
- **Calendar View**: Visual monthly calendar with event highlighting
- **Automated Reminders**: Browser notifications and in-app reminders before events
- **Search & Filter**: Find events quickly with search and date filtering
- **Data Export**: Export events to CSV or JSON format
- **Theme Support**: Light and dark mode with user preference saving
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **IST Timezone**: All times displayed in Indian Standard Time

## Tech Stack

- **Backend**: Python Flask 3.0
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Scheduling**: APScheduler for automated reminders
- **Storage**: JSON files (no database required)
- **Timezone**: pytz for IST handling

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   
   Open your browser and navigate to: `http://localhost:5000`

## PyCharm Setup

1. **Open Project in PyCharm**
   - File → Open → Select project folder

2. **Configure Python Interpreter**
   - File → Settings → Project → Python Interpreter
   - Click gear icon → Add → Virtualenv Environment
   - Select "Existing environment" and browse to `venv/Scripts/python.exe`

3. **Install Dependencies**
   - Open Terminal in PyCharm
   - Run: `pip install -r requirements.txt`

4. **Create Run Configuration**
   - Run → Edit Configurations → Add New → Python
   - Script path: Select `app.py`
   - Working directory: Project root
   - Click OK

5. **Run the Application**
   - Click the green Run button or press Shift+F10

## Project Structure

```
vraj-darshan/
├── app.py                 # Flask application entry point
├── auth.py                # Authentication module
├── events.py              # Event management module
├── reminders.py           # Reminder service
├── settings.py            # User settings module
├── storage.py             # JSON storage operations
├── routes.py              # Flask routes
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
├── data/                 # Data storage (created automatically)
│   ├── users.json        # User data
│   ├── events.json       # Event data
│   └── reminders/        # User reminder logs
├── templates/            # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── book_event.html
│   ├── events.html
│   ├── calendar.html
│   ├── settings.html
│   ├── 404.html
│   └── 500.html
└── static/               # Static files
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        ├── main.js       # Core JavaScript
        ├── events.js     # Event management
        ├── calendar.js   # Calendar functionality
        └── notifications.js  # Notification handling
```

## Usage Guide

### First Time Setup

1. **Register**: Create your first user account
2. **Login**: Sign in with your credentials
3. **Enable Notifications**: Allow browser notifications for reminders

### Creating Events

1. Click "Book Event" from home or navigation
2. Fill in event details:
   - Name (required)
   - Date (required, cannot be from previous month)
   - Time (required, 12-hour format with AM/PM)
   - Address (optional, max 250 characters)
   - Note (optional, max 500 characters)
3. Click "Save Event"

### Viewing Events

- **List View**: See all events with search and filter options
- **Calendar View**: Visual monthly calendar with event highlighting
- Click on any event to edit or delete

### Managing Settings

1. Go to Settings page
2. Configure:
   - Notification preferences (enable/disable)
   - Reminder lead time (1h, 6h, 12h, 24h, 48h)
   - Update username or password
3. View all registered users

### Exporting Data

- From Events page, click "Export CSV" or "Export JSON"
- Download file with all event data

## Features in Detail

### Multi-User Support

- Multiple users can register and use the application
- All users can see and manage all events
- Each event shows who created it
- User profiles are secure with hashed passwords

### Event Validation

- Cannot book events from previous calendar month
- Time must be in 12-hour format (e.g., 2:30 PM)
- Note limited to 500 characters
- Address limited to 250 characters

### Reminders

- Automated background checks every minute
- Configurable lead time (default 24 hours)
- Browser notifications (if permitted)
- In-app toast notifications (fallback)
- Reminders logged per user

### Theme Support

- Light and dark mode
- Toggle from navigation bar
- Preference saved per user
- Smooth transitions

## Troubleshooting

### Port Already in Use

If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, port=5001, use_reloader=False)
```

### Notifications Not Working

1. Check browser notification permissions
2. Ensure notifications are enabled in Settings
3. Try refreshing the page

### Data Not Saving

1. Check that `data/` directory exists
2. Verify file permissions
3. Check console for error messages

## Security Notes

- Change the SECRET_KEY in production
- Use environment variables for sensitive data
- Keep the `data/` directory secure
- Regular backups recommended

## Browser Compatibility

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support (notifications may require permission)
- Mobile browsers: Responsive design supported

## License

This project is created for educational and personal use.

## Support

For issues or questions, please check the troubleshooting section or review the code comments.
