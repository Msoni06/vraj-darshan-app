from flask import render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import login_user, logout_user, login_required, current_user
import auth
import events
import settings as settings_module
import reminders
import translations
import csv
import io
import json
from datetime import datetime


def get_user_language():
    """Get current user's language preference."""
    if current_user.is_authenticated:
        user_settings = settings_module.get_user_settings(current_user.username)
        return user_settings.get('language', 'en')
    return 'en'


def init_routes(app):
    """Initialize all routes for the Flask app."""
    
    @app.context_processor
    def inject_translations():
        """Inject translations into all templates."""
        lang = get_user_language()
        return {
            't': translations.get_all_translations(lang),
            'lang': lang
        }
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """User registration page."""
        if current_user.is_authenticated:
            return redirect(url_for('home'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Username and password are required.', 'error')
                return render_template('register.html')
            
            if auth.register_user(username, password):
                flash('Registration successful! Please log in.', 'success')
                return redirect(url_for('login'))
            else:
                flash('Username already exists.', 'error')
        
        return render_template('register.html')


    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """User login page."""
        if current_user.is_authenticated:
            return redirect(url_for('home'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            remember = request.form.get('remember') == 'on'
            
            user = auth.authenticate_user(username, password)
            if user:
                login_user(user, remember=remember)
                flash('Login successful!', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password.', 'error')
        
        return render_template('login.html')


    @app.route('/logout')
    @login_required
    def logout():
        """User logout."""
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('login'))


    @app.route('/')
    @login_required
    def home():
        """Home page with live clock and navigation buttons."""
        return render_template('home.html')


    @app.route('/book-event', methods=['GET', 'POST'])
    @login_required
    def book_event():
        """Event booking form."""
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            date = request.form.get('date', '')
            time = request.form.get('time', '')
            note = request.form.get('note', '').strip()
            address = request.form.get('address', '').strip()
            
            # Validation
            if not all([name, date, time]):
                flash('Name, date, and time are required.', 'error')
                return render_template('book_event.html')
            
            if not events.validate_event_date(date):
                flash('Cannot book events from the previous calendar month.', 'error')
                return render_template('book_event.html')
            
            if not events.validate_time_format(time):
                flash('Invalid time format. Use 12-hour format with AM/PM (e.g., 2:30 PM).', 'error')
                return render_template('book_event.html')
            
            if len(note) > 500:
                flash('Note must be 500 characters or less.', 'error')
                return render_template('book_event.html')
            
            if len(address) > 250:
                flash('Address must be 250 characters or less.', 'error')
                return render_template('book_event.html')
            
            # Create event
            event = events.create_event(name, date, time, note, address, current_user.username)
            if event:
                flash('Event created successfully!', 'success')
                return redirect(url_for('view_events'))
            else:
                flash('Failed to create event.', 'error')
        
        return render_template('book_event.html')


    @app.route('/events')
    @login_required
    def view_events():
        """View all events with pagination."""
        page = request.args.get('page', 1, type=int)
        per_page = 10
        
        all_events = events.get_all_events()
        
        # Sort by date (newest first)
        all_events.sort(key=lambda x: x['date'], reverse=True)
        
        # Pagination
        total = len(all_events)
        start = (page - 1) * per_page
        end = start + per_page
        paginated_events = all_events[start:end]
        
        total_pages = (total + per_page - 1) // per_page
        
        return render_template('events.html', 
                             events=paginated_events,
                             page=page,
                             total_pages=total_pages)


    @app.route('/events/search')
    @login_required
    def search_events():
        """Search events by query."""
        query = request.args.get('q', '')
        if query:
            results = events.search_events(query)
        else:
            results = events.get_all_events()
        
        return jsonify(results)


    @app.route('/events/<event_id>/edit', methods=['GET', 'POST'])
    @login_required
    def edit_event(event_id):
        """Edit an existing event."""
        event = events.get_event_by_id(event_id)
        if not event:
            flash('Event not found.', 'error')
            return redirect(url_for('view_events'))
        
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            date = request.form.get('date', '')
            time = request.form.get('time', '')
            note = request.form.get('note', '').strip()
            address = request.form.get('address', '').strip()
            
            # Validation
            if not all([name, date, time]):
                flash('Name, date, and time are required.', 'error')
                return render_template('book_event.html', event=event, edit_mode=True)
            
            if not events.validate_event_date(date):
                flash('Cannot book events from the previous calendar month.', 'error')
                return render_template('book_event.html', event=event, edit_mode=True)
            
            if not events.validate_time_format(time):
                flash('Invalid time format. Use 12-hour format with AM/PM.', 'error')
                return render_template('book_event.html', event=event, edit_mode=True)
            
            if len(note) > 500:
                flash('Note must be 500 characters or less.', 'error')
                return render_template('book_event.html', event=event, edit_mode=True)
            
            if len(address) > 250:
                flash('Address must be 250 characters or less.', 'error')
                return render_template('book_event.html', event=event, edit_mode=True)
            
            # Update event
            update_data = {
                'name': name,
                'date': date,
                'time': time,
                'note': note,
                'address': address
            }
            
            if events.update_event(event_id, update_data):
                flash('Event updated successfully!', 'success')
                return redirect(url_for('view_events'))
            else:
                flash('Failed to update event.', 'error')
        
        return render_template('book_event.html', event=event, edit_mode=True)


    @app.route('/events/<event_id>/delete', methods=['POST'])
    @login_required
    def delete_event(event_id):
        """Delete an event."""
        if events.delete_event(event_id):
            flash('Event deleted successfully!', 'success')
        else:
            flash('Failed to delete event.', 'error')
        
        return redirect(url_for('view_events'))


    @app.route('/calendar')
    @login_required
    def calendar():
        """Calendar view."""
        return render_template('calendar.html')


    @app.route('/calendar/events/<date>')
    @login_required
    def calendar_events(date):
        """Get events for a specific date."""
        date_events = events.get_events_by_date(date)
        return jsonify(date_events)


    @app.route('/settings', methods=['GET'])
    @login_required
    def settings():
        """Settings page."""
        user_settings = settings_module.get_user_settings(current_user.username)
        all_users = settings_module.get_all_users()
        return render_template('settings.html', 
                             settings=user_settings,
                             all_users=all_users)


    @app.route('/settings/notifications', methods=['POST'])
    @login_required
    def update_notifications():
        """Update notification settings."""
        notifications_enabled = request.form.get('notifications_enabled') == 'on'
        lead_time = int(request.form.get('reminder_lead_time', 24))
        
        settings_data = {
            'notifications_enabled': notifications_enabled,
            'reminder_lead_time': lead_time
        }
        
        if settings_module.update_user_settings(current_user.username, settings_data):
            flash('Notification settings updated!', 'success')
        else:
            flash('Failed to update settings.', 'error')
        
        return redirect(url_for('settings'))


    @app.route('/settings/profile', methods=['POST'])
    @login_required
    def update_profile():
        """Update user profile."""
        new_username = request.form.get('new_username', '').strip()
        new_password = request.form.get('new_password', '')
        
        update_data = {}
        
        if new_username and new_username != current_user.username:
            update_data['new_username'] = new_username
        
        if new_password:
            update_data['new_password'] = new_password
        
        if update_data:
            if settings_module.update_user_profile(current_user.username, update_data):
                flash('Profile updated successfully!', 'success')
                if 'new_username' in update_data:
                    # Re-login with new username
                    logout_user()
                    return redirect(url_for('login'))
            else:
                flash('Failed to update profile. Username may already exist.', 'error')
        
        return redirect(url_for('settings'))


    @app.route('/settings/theme', methods=['POST'])
    @login_required
    def update_theme():
        """Update theme preference."""
        theme = request.json.get('theme', 'light')
        
        if settings_module.update_user_settings(current_user.username, {'theme': theme}):
            return jsonify({'success': True})
        
        return jsonify({'success': False}), 400


    @app.route('/settings/language', methods=['POST'])
    @login_required
    def update_language():
        """Update language preference."""
        language = request.form.get('language', 'en')
        
        if settings_module.update_user_settings(current_user.username, {'language': language}):
            flash('Language updated successfully! લેંગ્વેજ સફળતાપૂર્વક અપડેટ થઈ!', 'success')
        else:
            flash('Failed to update language.', 'error')
        
        return redirect(url_for('settings'))


    @app.route('/export/csv')
    @login_required
    def export_csv():
        """Export events as CSV."""
        all_events = events.get_all_events()
        
        # Create CSV in memory
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['ID', 'Name', 'Date', 'Time', 'Note', 'Address', 'Created By', 'Created At', 'Updated At'])
        
        # Write data
        for event in all_events:
            writer.writerow([
                event['id'],
                event['name'],
                event['date'],
                event['time'],
                event.get('note', ''),
                event.get('address', ''),
                event['created_by'],
                event['created_at'],
                event['updated_at']
            ])
        
        # Prepare response
        output.seek(0)
        return send_file(
            io.BytesIO(output.getvalue().encode('utf-8')),
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'vraj_darshan_events_{datetime.now().strftime("%Y%m%d")}.csv'
        )


    @app.route('/export/json')
    @login_required
    def export_json():
        """Export events as JSON."""
        all_events = events.get_all_events()
        
        return send_file(
            io.BytesIO(json.dumps(all_events, indent=2).encode('utf-8')),
            mimetype='application/json',
            as_attachment=True,
            download_name=f'vraj_darshan_events_{datetime.now().strftime("%Y%m%d")}.json'
        )


    @app.route('/api/reminders')
    @login_required
    def api_reminders():
        """Get pending reminders for current user."""
        pending = reminders.get_pending_reminders(current_user.username)
        return jsonify(pending)


    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return render_template('404.html'), 404


    @app.errorhandler(500)
    def server_error(error):
        return render_template('500.html'), 500
