# Implementation Plan

- [x] 1. Set up project structure and dependencies


  - Create Flask project directory structure with folders: templates, static/css, static/js, data
  - Create requirements.txt with Flask, Flask-Login, APScheduler, pytz, Werkzeug dependencies
  - Create .gitignore file to exclude data directory and virtual environment
  - Initialize data directory with empty users.json and events.json files
  - _Requirements: 1.3, 4.8_


- [x] 2. Implement storage module for JSON file operations

  - Create storage.py with functions to load and save JSON files
  - Implement ensure_data_directory() to create data folder and reminders subfolder if missing
  - Implement get_users(), save_users(), get_events(), save_events() functions
  - Implement get_user_reminders() and save_user_reminders() with username-specific file paths
  - Add error handling for FileNotFoundError and JSONDecodeError with default empty data structures
  - _Requirements: 1.3, 4.8, 7.5_



- [x] 3. Implement authentication module with secure password handling


  - Create auth.py with User class compatible with Flask-Login
  - Implement hash_password() using Werkzeug's generate_password_hash
  - Implement verify_password() using Werkzeug's check_password_hash
  - Implement register_user() to create new user with hashed password and default settings
  - Implement authenticate_user() to validate credentials against stored users
  - Implement load_user() for Flask-Login user loader
  - Add validation to prevent duplicate usernames during registration

  - _Requirements: 1.1, 1.2, 1.4, 8.5_




- [ ] 4. Implement event management module with validation
  - Create events.py with event CRUD functions
  - Implement create_event() to generate UUID, timestamps, and store event with created_by field
  - Implement validate_event_date() to reject dates from previous calendar month
  - Implement get_all_events(), get_event_by_id(), update_event(), delete_event() functions
  - Implement search_events() with text matching across name, note, and address fields
  - Implement filter_events_by_date_range() and get_events_by_date() for calendar integration

  - Add validation for note length (500 chars) and address length (250 chars)


  - Add validation for 12-hour time format with AM/PM
  - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 5.7, 11.4_


- [ ] 5. Implement user settings module
  - Create settings.py with functions to manage user preferences
  - Implement get_user_settings() to retrieve theme, notifications_enabled, and reminder_lead_time

  - Implement update_user_settings() to save notification and theme preferences


  - Implement update_user_profile() to change username and password with re-hashing
  - Implement get_all_users() to return list of usernames for profiles display
  - Set default values: theme='light', notifications_enabled=true, reminder_lead_time=24

  - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.6, 9.4_

- [ ] 6. Implement reminder service with APScheduler
  - Create reminders.py with background reminder checking logic


  - Implement check_reminders() to iterate through all events and check if within lead time
  - Implement should_send_reminder() to compare event time with current time plus lead time
  - Implement send_notification() to prepare notification data for frontend
  - Implement log_reminder() to save reminder records to data/reminders/username.json
  - Add logic to skip reminders that have already been sent for an event
  - Configure timezone handling using pytz for Asia/Kolkata
  - _Requirements: 7.1, 7.2, 7.5, 7.6, 11.1_

- [x] 7. Create Flask application entry point and configuration


  - Create app.py with Flask app initialization
  - Configure secret key for session management
  - Initialize Flask-Login with login manager
  - Initialize APScheduler with BackgroundScheduler
  - Configure scheduler to run check_reminders() every 1 minute

  - Set timezone to Asia/Kolkata using pytz
  - Start scheduler when app runs


  - Add app context for scheduler jobs
  - _Requirements: 7.1, 11.1_

- [ ] 8. Implement authentication routes
  - Create routes.py and implement /register route (GET/POST)
  - Implement /login route (GET/POST) with session creation

  - Implement /logout route to clear session


  - Add Flask-Login's login_required decorator for protected routes
  - Add redirect logic to send unauthenticated users to login page
  - Implement first-run detection to show registration form
  - _Requirements: 1.1, 1.4, 1.5_

- [ ] 9. Implement home page route and template
  - Create / route in routes.py to render home page

  - Create templates/base.html with navigation bar, theme toggle, and background overlay
  - Create templates/home.html extending base template

  - Add four navigation buttons: Book Event, View & Update Events, Calendar, Settings

  - Add container for live clock display
  - Add user profile indicator showing logged-in username
  - _Requirements: 3.1, 3.3, 9.2_

- [x] 10. Implement book event route and form template

  - Create /book-event route (GET/POST) in routes.py
  - Create templates/book_event.html with event form
  - Add form fields: name (text), date (date picker), time (12-hour with AM/PM), note (textarea), address (textarea)
  - Add character counters for note (500) and address (250) fields
  - Add Save button (primary, right-aligned) and Cancel button
  - Implement server-side validation for all fields
  - Call create_event() on valid submission and redirect to events list
  - Display validation errors using Flask flash messages
  - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7_

- [ ] 11. Implement events list route and template
  - Create /events route in routes.py to display all events
  - Create templates/events.html with event cards layout
  - Display event name, date, time, address, note, and created_by for each event
  - Add Edit and Delete buttons for each event card
  - Implement pagination with 10 events per page
  - Add page navigation controls (Previous/Next)
  - _Requirements: 5.1, 5.3, 5.6, 2.1, 2.2_

- [x] 12. Implement event search and filtering



  - Create /events/search route to handle search queries

  - Add search bar to events.html template
  - Implement client-side search using JavaScript to filter displayed events
  - Add date range filter inputs (start date, end date)
  - Add filter buttons for "Upcoming" and "Past" events
  - Update event list dynamically based on active filters
  - _Requirements: 5.2, 5.4, 5.5_



- [ ] 13. Implement event edit and delete routes
  - Create /events/<id>/edit route (GET/POST) in routes.py
  - Reuse book_event.html template with pre-filled data for editing
  - Implement update_event() call with validation
  - Update updated_at timestamp on successful edit
  - Create /events/<id>/delete route (POST) in routes.py
  - Add JavaScript confirmation dialog before deletion
  - Call delete_event() and redirect to events list


  - _Requirements: 5.6, 5.7, 5.8, 2.4, 2.5_


- [ ] 14. Implement calendar view route and template
  - Create /calendar route in routes.py
  - Create templates/calendar.html with monthly calendar grid
  - Add month navigation controls (Previous/Next month)
  - Render calendar grid with day numbers for current month

  - Query events for current month and mark dates with events
  - Apply grey shading to dates that have events
  - _Requirements: 6.1, 6.2_


- [ ] 15. Implement calendar event modal
  - Create /calendar/events/<date> route to return events for specific date
  - Add modal component to calendar.html template
  - Implement JavaScript to handle date click and fetch events via AJAX
  - Display event name, date, time, address, note, and created_by in modal
  - Handle multiple events on same date by listing all events

  - Add close button to modal
  - _Requirements: 6.3, 6.4, 6.5_

- [ ] 16. Implement settings page route and template
  - Create /settings route in routes.py
  - Create templates/settings.html with three sections: Notifications, Profile, Users List
  - Add notification toggle switch (enable/disable)
  - Add reminder lead time dropdown with options: 24h, 12h, 6h, 1h


  - Add profile update form with username and password fields
  - Display list of all registered usernames (without passwords)

  - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.6_

- [ ] 17. Implement settings update routes
  - Create /settings/notifications route (POST) to update notification preferences

  - Create /settings/profile route (POST) to update username and password
  - Call update_user_settings() for notification changes
  - Call update_user_profile() for profile changes with password re-hashing

  - Add validation and error handling for both routes

  - Display success/error messages using Flask flash
  - _Requirements: 8.2, 8.3, 8.4, 8.5_

- [x] 18. Implement data export functionality


  - Create /export/csv route to generate CSV file of all events

  - Create /export/json route to generate JSON file of all events
  - Use Python csv module for CSV generation
  - Include all event fields in export: id, name, date, time, note, address, created_by, timestamps
  - Set appropriate Content-Type and Content-Disposition headers for file download
  - Add export buttons to events list page
  - _Requirements: 10.1, 10.2, 10.3, 10.4_

- [x] 19. Implement frontend JavaScript for live clock


  - Create static/js/main.js with updateClock() function
  - Use JavaScript Date object with Asia/Kolkata timezone
  - Format time in 12-hour format with AM/PM
  - Update clock display every 1 second using setInterval
  - Display formatted date and time on home page
  - _Requirements: 3.1, 3.2, 11.1, 11.2_

- [ ] 20. Implement theme toggle functionality
  - Add toggleTheme() function to main.js
  - Store theme preference in localStorage
  - Apply theme class to body element (light-theme/dark-theme)
  - Load saved theme on page load with initTheme() function
  - Update user settings in backend when theme changes
  - Add theme toggle button to navigation bar
  - _Requirements: 9.3, 9.4_

- [ ] 21. Implement notification JavaScript module
  - Create static/js/notifications.js
  - Implement checkNotificationSupport() to detect browser Notification API
  - Implement requestNotificationPermission() to ask user for permission

  - Implement sendBrowserNotification() to show browser notifications
  - Implement showInAppNotification() as fallback toast notification
  - Implement pollForReminders() to check for new reminders via AJAX
  - Call pollForReminders() every 30 seconds
  - _Requirements: 7.3, 7.4_

- [x] 22. Implement event management JavaScript

  - Create static/js/events.js
  - Implement validateEventForm() for client-side validation
  - Add date validation to prevent previous month selection
  - Add character count validation for note and address fields
  - Implement deleteEvent() with confirmation dialog
  - Implement exportEvents() to trigger CSV/JSON download
  - Add event listeners to form submit and delete buttons
  - _Requirements: 4.5, 5.2, 10.1_



- [-] 23. Implement calendar JavaScript module


  - Create static/js/calendar.js
  - Implement renderCalendar() to generate calendar grid for given month/year
  - Implement loadEventsForDate() to fetch events via AJAX
  - Implement showEventModal() to display event details in modal
  - Implement navigateMonth() to change displayed month

  - Add click handlers to calendar dates
  - Highlight dates with events using grey background
  - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_


- [x] 24. Create CSS styles with theme support

  - Create static/css/style.css
  - Define CSS variables for light theme colors

  - Define CSS variables for dark theme colors
  - Style navigation bar with links and theme toggle button
  - Style background overlay for Vraj Darshan image
  - Style event cards with proper spacing and shadows
  - Style calendar grid with responsive layout
  - Style modal popup for event details
  - Add responsive breakpoints for mobile, tablet, desktop
  - _Requirements: 9.1, 9.3, 9.5_

- [ ] 25. Create authentication templates
  - Create templates/register.html with registration form
  - Create templates/login.html with login form
  - Add username and password fields to both forms

  - Add form validation and error message display
  - Style forms consistently with Bootstrap classes
  - Add links to switch between register and login pages
  - _Requirements: 1.1, 1.4_

- [ ] 26. Add flash message display to base template
  - Add flash message container to base.html

  - Style flash messages with Bootstrap alert classes
  - Implement auto-dismiss for flash messages after 5 seconds
  - Add close button to flash messages
  - Display different colors for success, error, warning, info messages
  - _Requirements: 9.6_



- [x] 27. Implement reminder notification endpoint

  - Create /api/reminders route to return pending reminders for logged-in user
  - Query events within lead time that haven't been sent
  - Return JSON array of reminder objects with event details
  - Mark reminders as sent after delivery


  - Add CSRF protection for API endpoint
  - _Requirements: 7.1, 7.2, 7.5_

- [x] 28. Add form validation and error handling

  - Add HTML5 validation attributes to all form inputs (required, maxlength, pattern)
  - Implement server-side validation for all form submissions

  - Display inline error messages below form fields
  - Prevent form submission if validation fails
  - Add validation for time format (12-hour with AM/PM)
  - Add validation for date format (YYYY-MM-DD)
  - _Requirements: 4.5, 9.6, 11.4_


- [x] 29. Implement timezone handling throughout application


  - Import pytz and set timezone to Asia/Kolkata in app.py
  - Convert all datetime objects to IST before display
  - Store timestamps in ISO 8601 format with timezone info
  - Use timezone-aware datetime for reminder calculations
  - Format displayed times in 12-hour format with AM/PM
  - Test timezone conversion with different system timezones

  - _Requirements: 11.1, 11.2, 11.3_

- [ ] 30. Add background image and overlay styling
  - Add Vraj Darshan background image to static/images folder
  - Apply background image to body element in CSS
  - Add semi-transparent white overlay for readability
  - Ensure background is fixed and covers entire viewport
  - Test overlay opacity for both light and dark themes

  - _Requirements: 9.5_

- [ ] 31. Implement pagination logic for events list
  - Calculate total pages based on event count and page size (10)

  - Add page parameter to /events route
  - Slice events array to show only current page items
  - Add Previous/Next buttons with disabled state on first/last page
  - Add page number display (e.g., "Page 2 of 5")
  - Preserve search and filter parameters during pagination
  - _Requirements: 5.3_

- [ ] 32. Add accessibility features
  - Add ARIA labels to all form inputs and buttons

  - Use semantic HTML elements (nav, main, section, article)

  - Ensure proper heading hierarchy (h1, h2, h3)
  - Add alt text to background image
  - Test keyboard navigation for all interactive elements
  - Add focus indicators for keyboard users
  - Add screen reader announcements for dynamic content



  - _Requirements: 9.1_



- [ ] 33. Create requirements.txt and setup documentation
  - List all Python dependencies with versions in requirements.txt


  - Create README.md with project overview and features

  - Add installation instructions for virtual environment setup
  - Add instructions to install dependencies using pip
  - Add instructions to run Flask development server
  - Add PyCharm-specific setup steps


  - Document data directory structure
  - _Requirements: 1.3_

- [ ] 34. Implement error pages
  - Create templates/404.html for page not found errors
  - Create templates/500.html for server errors
  - Register error handlers in app.py for 404 and 500 status codes
  - Style error pages consistently with application theme
  - Add navigation link back to home page
  - _Requirements: 9.1_

- [ ] 35. Add confirmation dialogs for destructive actions
  - Implement JavaScript confirmation for event deletion
  - Implement JavaScript confirmation for profile changes
  - Use Bootstrap modal for confirmation dialogs
  - Add "Are you sure?" message with Yes/No buttons
  - Prevent action if user clicks No or closes dialog
  - _Requirements: 2.5_

- [ ] 36. Implement session timeout and security
  - Set secure session configuration in app.py
  - Configure session timeout (e.g., 30 minutes)
  - Set HTTP-only flag for session cookies
  - Generate secure random secret key
  - Add CSRF protection to all POST routes
  - Implement logout on session expiration
  - _Requirements: 1.4, 1.5_

- [ ] 37. Add loading indicators for async operations
  - Add spinner/loading indicator for AJAX requests
  - Show loading state during event search and filtering
  - Show loading state during calendar event fetch
  - Show loading state during export operations
  - Disable buttons during processing to prevent double-submission
  - _Requirements: 9.1_

- [ ] 38. Implement responsive design testing and fixes
  - Test layout on mobile devices (320px - 480px width)
  - Test layout on tablets (768px - 1024px width)
  - Test layout on desktop (1024px+ width)
  - Adjust calendar grid for mobile view
  - Make navigation bar collapsible on mobile
  - Ensure forms are usable on small screens
  - Test touch interactions for mobile users
  - _Requirements: 9.1_
