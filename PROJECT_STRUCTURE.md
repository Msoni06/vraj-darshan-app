# Vraj Darshan - Project Structure

## 📁 Complete Directory Tree

```
vraj-darshan/
│
├── 📁 .kiro/                          # Kiro IDE specifications
│   └── 📁 specs/
│       └── 📁 vraj-darshan-app/
│           ├── requirements.md        # Project requirements
│           ├── design.md              # Design document
│           └── tasks.md               # Implementation tasks
│
├── 📁 data/                           # Data storage (auto-created)
│   ├── users.json                     # User accounts
│   ├── events.json                    # Event data
│   └── 📁 reminders/                  # User reminder logs
│       ├── user1.json
│       └── user2.json
│
├── 📁 templates/                      # HTML templates
│   ├── base.html                      # Master template
│   ├── home.html                      # Home page
│   ├── login.html                     # Login page
│   ├── register.html                  # Registration page
│   ├── book_event.html                # Event form
│   ├── events.html                    # Event list
│   ├── calendar.html                  # Calendar view
│   ├── settings.html                  # Settings page
│   ├── 404.html                       # Error page
│   └── 500.html                       # Error page
│
├── 📁 static/                         # Static files
│   ├── 📁 css/
│   │   └── style.css                  # Custom styles
│   └── 📁 js/
│       ├── main.js                    # Core JavaScript
│       ├── events.js                  # Event management
│       ├── calendar.js                # Calendar rendering
│       └── notifications.js           # Notifications
│
├── 📄 app.py                          # Flask application entry point
├── 📄 auth.py                         # Authentication module
├── 📄 events.py                       # Event management module
├── 📄 reminders.py                    # Reminder service
├── 📄 settings.py                     # User settings module
├── 📄 storage.py                      # JSON storage operations
├── 📄 routes.py                       # Flask routes
│
├── 📄 requirements.txt                # Python dependencies
├── 📄 .gitignore                      # Git ignore rules
│
├── 📄 setup.bat                       # Windows setup script
├── 📄 setup.sh                        # Linux/macOS setup script
├── 📄 run.bat                         # Windows run script
├── 📄 run.sh                          # Linux/macOS run script
├── 📄 test_app.py                     # Verification script
│
├── 📄 README.md                       # Main documentation
├── 📄 QUICKSTART.md                   # Quick start guide
├── 📄 DEPLOYMENT.md                   # Deployment guide
├── 📄 PYCHARM_SETUP.md                # PyCharm setup guide
├── 📄 FEATURES.md                     # Feature list
├── 📄 PROJECT_SUMMARY.md              # Project summary
└── 📄 PROJECT_STRUCTURE.md            # This file
```

## 🎯 File Purposes

### Backend Python Files

| File | Purpose | Lines | Key Functions |
|------|---------|-------|---------------|
| **app.py** | Main application | ~60 | Flask init, scheduler setup |
| **auth.py** | Authentication | ~100 | User class, login, register |
| **events.py** | Event management | ~150 | CRUD operations, validation |
| **reminders.py** | Reminder service | ~120 | Check reminders, send notifications |
| **settings.py** | User settings | ~80 | Get/update settings, profiles |
| **storage.py** | Data storage | ~70 | JSON read/write operations |
| **routes.py** | Flask routes | ~250 | All HTTP endpoints |

### Frontend Template Files

| File | Purpose | Lines | Key Features |
|------|---------|-------|--------------|
| **base.html** | Master template | ~100 | Navigation, flash messages |
| **home.html** | Home page | ~60 | Live clock, action buttons |
| **login.html** | Login page | ~70 | Login form |
| **register.html** | Registration | ~70 | Registration form |
| **book_event.html** | Event form | ~80 | Create/edit events |
| **events.html** | Event list | ~120 | List, search, filter |
| **calendar.html** | Calendar view | ~60 | Monthly calendar |
| **settings.html** | Settings page | ~100 | User preferences |
| **404.html** | Error page | ~20 | Page not found |
| **500.html** | Error page | ~20 | Server error |

### Frontend JavaScript Files

| File | Purpose | Lines | Key Functions |
|------|---------|-------|---------------|
| **main.js** | Core utilities | ~150 | Theme, clock, toast, loading |
| **events.js** | Event management | ~120 | Validation, search, filter |
| **calendar.js** | Calendar | ~150 | Render calendar, load events |
| **notifications.js** | Notifications | ~80 | Browser/toast notifications |

### Frontend CSS Files

| File | Purpose | Lines | Key Features |
|------|---------|-------|--------------|
| **style.css** | Custom styles | ~400 | Themes, responsive, animations |

### Documentation Files

| File | Purpose | Pages | Target Audience |
|------|---------|-------|-----------------|
| **README.md** | Main docs | 5 | All users |
| **QUICKSTART.md** | Quick start | 2 | New users |
| **DEPLOYMENT.md** | Deployment | 8 | DevOps/Admins |
| **PYCHARM_SETUP.md** | IDE setup | 6 | Developers |
| **FEATURES.md** | Feature list | 7 | All users |
| **PROJECT_SUMMARY.md** | Summary | 4 | Project managers |
| **PROJECT_STRUCTURE.md** | Structure | 3 | Developers |

### Setup & Configuration Files

| File | Purpose | Type |
|------|---------|------|
| **requirements.txt** | Python dependencies | Config |
| **.gitignore** | Git ignore rules | Config |
| **setup.bat** | Windows setup | Script |
| **setup.sh** | Linux/macOS setup | Script |
| **run.bat** | Windows run | Script |
| **run.sh** | Linux/macOS run | Script |
| **test_app.py** | Verification | Script |

## 🔄 Data Flow

### User Registration Flow
```
User Input → routes.py → auth.py → storage.py → data/users.json
```

### Event Creation Flow
```
User Input → routes.py → events.py → storage.py → data/events.json
```

### Reminder Flow
```
APScheduler → reminders.py → storage.py → data/events.json
                ↓
        Browser Notification / Toast
                ↓
        storage.py → data/reminders/[user].json
```

### Theme Toggle Flow
```
User Click → main.js → localStorage → routes.py → settings.py → storage.py
```

## 🎨 Template Inheritance

```
base.html (Master Template)
    ├── home.html
    ├── book_event.html
    ├── events.html
    ├── calendar.html
    ├── settings.html
    ├── 404.html
    └── 500.html

login.html (Standalone)
register.html (Standalone)
```

## 📊 Module Dependencies

### Backend Dependencies
```
app.py
    ├── flask
    ├── flask_login
    ├── apscheduler
    ├── pytz
    ├── storage
    ├── auth
    ├── reminders
    └── routes

routes.py
    ├── flask
    ├── flask_login
    ├── auth
    ├── events
    ├── settings
    └── reminders

auth.py
    ├── werkzeug.security
    ├── flask_login
    └── storage

events.py
    ├── uuid
    ├── datetime
    ├── pytz
    └── storage

reminders.py
    ├── datetime
    ├── pytz
    ├── storage
    └── settings

settings.py
    ├── storage
    └── auth

storage.py
    ├── json
    ├── os
    └── pathlib
```

### Frontend Dependencies
```
base.html
    ├── Bootstrap 5.3
    ├── Bootstrap Icons
    ├── style.css
    └── main.js

All Pages
    ├── base.html
    └── Page-specific JS
```

## 🗂️ Data Storage Structure

### users.json
```json
[
  {
    "username": "string",
    "password_hash": "string",
    "created_at": "ISO 8601",
    "settings": {
      "theme": "light|dark",
      "notifications_enabled": boolean,
      "reminder_lead_time": integer
    }
  }
]
```

### events.json
```json
[
  {
    "id": "UUID",
    "name": "string",
    "date": "YYYY-MM-DD",
    "time": "HH:MM AM/PM",
    "note": "string (max 500)",
    "address": "string (max 250)",
    "created_by": "username",
    "created_at": "ISO 8601",
    "updated_at": "ISO 8601"
  }
]
```

### reminders/[username].json
```json
[
  {
    "event_id": "UUID",
    "sent_at": "ISO 8601",
    "method": "browser|toast",
    "status": "sent|failed"
  }
]
```

## 🔐 Security Layers

```
User Input
    ↓
Client-Side Validation (JavaScript)
    ↓
Server-Side Validation (Python)
    ↓
Password Hashing (Werkzeug)
    ↓
Session Management (Flask-Login)
    ↓
Secure Storage (JSON with proper permissions)
```

## 🚀 Request Flow

### Page Request
```
Browser → Flask → routes.py → Template → Browser
```

### API Request
```
Browser → AJAX → Flask → routes.py → Module → JSON Response → Browser
```

### Form Submission
```
Browser → Form → routes.py → Validation → Module → Storage → Redirect → Browser
```

## 📈 Scalability Considerations

### Current Architecture (JSON Files)
- ✅ Simple setup
- ✅ No database required
- ✅ Easy backup
- ⚠️ Limited to single server
- ⚠️ File locking on concurrent writes

### Future Migration Path
```
JSON Files → SQLite → PostgreSQL/MySQL
    ↓
Single Server → Load Balanced → Distributed
```

## 🎯 Code Organization Principles

### Separation of Concerns
- **app.py**: Application initialization
- **routes.py**: HTTP handling
- **auth.py**: Authentication logic
- **events.py**: Business logic
- **storage.py**: Data persistence
- **templates/**: Presentation
- **static/**: Assets

### Modularity
- Each module has single responsibility
- Minimal coupling between modules
- Easy to test and maintain
- Clear interfaces

### Naming Conventions
- **Files**: lowercase_with_underscores.py
- **Classes**: PascalCase
- **Functions**: snake_case
- **Constants**: UPPER_CASE
- **Templates**: lowercase.html
- **CSS Classes**: kebab-case

## 📝 File Size Summary

| Category | Files | Total Lines |
|----------|-------|-------------|
| Python Backend | 7 | ~900 |
| HTML Templates | 10 | ~900 |
| JavaScript | 4 | ~500 |
| CSS | 1 | ~400 |
| Documentation | 7 | ~2,000 |
| **Total** | **29** | **~4,700** |

## 🎊 Conclusion

The project structure is:
- ✅ Well-organized
- ✅ Modular
- ✅ Documented
- ✅ Scalable
- ✅ Maintainable
- ✅ Easy to understand

Each file has a clear purpose and follows consistent naming conventions. The separation of concerns makes the codebase easy to navigate and maintain.

---

**Last Updated**: November 2024
**Version**: 1.0.0
