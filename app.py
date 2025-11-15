from flask import Flask
from flask_login import LoginManager
from apscheduler.schedulers.background import BackgroundScheduler
import pytz
import os
import secrets
import storage
import auth
import reminders
from datetime import timedelta

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', secrets.token_hex(32))
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30)
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Set timezone
IST = pytz.timezone('Asia/Kolkata')

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(username):
    return auth.load_user(username)

# Ensure data directory exists
storage.ensure_data_directory()

# Register custom Jinja filters
@app.template_filter('ddmmyyyy')
def format_date_ddmmyyyy(date_str):
    """Convert YYYY-MM-DD to DD-MM-YYYY format."""
    from datetime import datetime
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%d-%m-%Y')
    except:
        return date_str

# Initialize APScheduler
scheduler = BackgroundScheduler(timezone=IST)

def scheduled_reminder_check():
    """Wrapper function to run reminder checks with app context."""
    with app.app_context():
        reminders.check_reminders()

# Add job to check reminders every minute
scheduler.add_job(
    func=scheduled_reminder_check,
    trigger='interval',
    minutes=1,
    id='reminder_check',
    replace_existing=True
)

# Import and initialize routes
import routes
routes.init_routes(app)

if __name__ == '__main__':
    # Start scheduler
    scheduler.start()
    
    # Get port from environment variable (for deployment) or use 5000 (for local)
    port = int(os.environ.get('PORT', 5000))
    
    try:
        app.run(host='0.0.0.0', port=port, debug=True, use_reloader=False)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
