# Vraj Darshan - Quick Start Guide

## Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
# Create and activate virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 3: Create Your First Account

1. Open your browser and go to `http://localhost:5000`
2. You'll be redirected to the registration page
3. Create your username and password
4. Login and start creating events!

## First Time Usage

### Enable Notifications (Optional)

1. When prompted, allow browser notifications
2. Go to Settings to configure reminder lead time
3. Default is 24 hours before events

### Create Your First Event

1. Click "Book Event" from the home page
2. Fill in the event details:
   - **Name**: Required
   - **Date**: Required (cannot be from previous month)
   - **Time**: Required (12-hour format, e.g., 2:30 PM)
   - **Address**: Optional (max 250 characters)
   - **Note**: Optional (max 500 characters)
3. Click "Save Event"

### View Events

- **List View**: Click "View & Update Events" to see all events
- **Calendar View**: Click "Calendar" to see monthly view
- Click on any event to edit or delete

## Key Features

✅ Multi-user support - all users can see and manage all events
✅ Automated reminders - get notified before events
✅ Calendar visualization - see events on a monthly calendar
✅ Search and filter - find events quickly
✅ Export data - download events as CSV or JSON
✅ Dark/Light theme - toggle from navigation bar
✅ Responsive design - works on mobile, tablet, and desktop

## Tips

- **Theme Toggle**: Click the moon/sun icon in the navigation bar
- **Export Data**: Use the export buttons on the Events page
- **Search Events**: Use the search bar on the Events page
- **Filter Events**: Select "Upcoming" or "Past" to filter events
- **Edit Events**: Any user can edit any event
- **Delete Events**: Confirmation dialog prevents accidental deletion

## Troubleshooting

### Port Already in Use

If you see "Address already in use", change the port in `app.py`:

```python
app.run(debug=True, port=5001, use_reloader=False)
```

### Notifications Not Working

1. Check browser notification permissions
2. Enable notifications in Settings
3. Refresh the page

### Data Not Saving

1. Check that the `data/` directory exists
2. Verify you have write permissions
3. Check the console for error messages

## Need Help?

- Check the full README.md for detailed documentation
- Review the code comments for implementation details
- Ensure all dependencies are installed correctly

## Security Note

⚠️ **Important**: Change the SECRET_KEY in production!

Set an environment variable:
```bash
# Windows
set SECRET_KEY=your-secure-random-key-here

# macOS/Linux
export SECRET_KEY=your-secure-random-key-here
```

## What's Next?

- Invite other users to register and collaborate
- Set up automated reminders for important events
- Export your data regularly for backup
- Customize the theme to your preference

Enjoy using Vraj Darshan! 🎉
