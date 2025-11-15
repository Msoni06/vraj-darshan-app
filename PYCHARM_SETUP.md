# PyCharm Setup Guide for Vraj Darshan

## Step-by-Step Setup in PyCharm

### Step 1: Open Project

1. Launch PyCharm
2. Click **File → Open**
3. Navigate to the `vraj-darshan` folder
4. Click **OK**

### Step 2: Configure Python Interpreter

1. Go to **File → Settings** (or **PyCharm → Preferences** on macOS)
2. Navigate to **Project: vraj-darshan → Python Interpreter**
3. Click the **⚙️ gear icon** → **Add**
4. Select **Virtualenv Environment**
5. Choose **New environment**
6. Set location to: `<project-path>\venv`
7. Base interpreter: Select your Python 3.8+ installation
8. Click **OK**

### Step 3: Install Dependencies

#### Option A: Using PyCharm Terminal

1. Open Terminal in PyCharm (bottom panel)
2. The virtual environment should activate automatically
3. Run:
   ```bash
   pip install -r requirements.txt
   ```

#### Option B: Using PyCharm Package Manager

1. Go to **File → Settings → Project → Python Interpreter**
2. Click the **+** button
3. Search for and install each package:
   - Flask
   - Flask-Login
   - APScheduler
   - pytz
   - Werkzeug

### Step 4: Create Run Configuration

1. Click **Run → Edit Configurations**
2. Click the **+** button → **Python**
3. Configure:
   - **Name**: `Vraj Darshan`
   - **Script path**: Click folder icon and select `app.py`
   - **Working directory**: Should be project root (auto-filled)
   - **Python interpreter**: Select the venv interpreter
4. Click **OK**

### Step 5: Run the Application

1. Click the **▶️ Run** button (or press **Shift+F10**)
2. The application will start in the Run panel
3. Look for the message: `Running on http://127.0.0.1:5000`
4. Click the link or open browser to `http://localhost:5000`

## PyCharm Features to Use

### 1. Code Navigation

- **Ctrl+Click** (Cmd+Click on macOS) on any function to jump to definition
- **Ctrl+B** to go to declaration
- **Alt+F7** to find usages

### 2. Debugging

1. Set breakpoints by clicking in the gutter (left of line numbers)
2. Click **🐛 Debug** button (or press **Shift+F9**)
3. Use debug panel to:
   - Step through code
   - Inspect variables
   - Evaluate expressions

### 3. Code Completion

- PyCharm provides intelligent code completion
- Press **Ctrl+Space** for suggestions
- Press **Ctrl+Shift+Space** for smart type completion

### 4. Refactoring

- **Shift+F6**: Rename
- **Ctrl+Alt+M**: Extract method
- **Ctrl+Alt+V**: Extract variable

### 5. Version Control

- **VCS → Enable Version Control Integration**
- Use Git panel at bottom for commits and pushes

## Project Structure in PyCharm

```
vraj-darshan/
├── 📁 venv/                    # Virtual environment (auto-created)
├── 📁 data/                    # Data storage (created on first run)
│   ├── users.json
│   ├── events.json
│   └── 📁 reminders/
├── 📁 templates/               # HTML templates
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
├── 📁 static/                  # Static files
│   ├── 📁 css/
│   │   └── style.css
│   └── 📁 js/
│       ├── main.js
│       ├── events.js
│       ├── calendar.js
│       └── notifications.js
├── 📄 app.py                   # Main application
├── 📄 auth.py                  # Authentication
├── 📄 events.py                # Event management
├── 📄 reminders.py             # Reminder service
├── 📄 settings.py              # User settings
├── 📄 storage.py               # JSON storage
├── 📄 routes.py                # Flask routes
├── 📄 requirements.txt         # Dependencies
└── 📄 README.md                # Documentation
```

## Useful PyCharm Shortcuts

### General

- **Ctrl+Shift+A**: Find action
- **Double Shift**: Search everywhere
- **Ctrl+E**: Recent files
- **Ctrl+Shift+F**: Find in files

### Editing

- **Ctrl+D**: Duplicate line
- **Ctrl+Y**: Delete line
- **Ctrl+/**: Comment/uncomment line
- **Ctrl+Shift+↑/↓**: Move line up/down

### Running

- **Shift+F10**: Run
- **Shift+F9**: Debug
- **Ctrl+F2**: Stop
- **Ctrl+Shift+F10**: Run context configuration

## Configuring Flask in PyCharm Professional

If you have PyCharm Professional:

1. **File → Settings → Languages & Frameworks → Flask**
2. Enable Flask integration
3. Set template folder: `templates`
4. Set static folder: `static`

This enables:
- Template syntax highlighting
- URL completion
- Template debugging

## Database Tools (Optional)

While this project uses JSON files, you can view them in PyCharm:

1. Right-click on `data/users.json` or `data/events.json`
2. Select **Open With → JSON Editor**
3. PyCharm will format and validate the JSON

## Live Templates (Code Snippets)

Create custom snippets for common patterns:

1. **File → Settings → Editor → Live Templates**
2. Click **+** to add new template
3. Example template for Flask route:

```python
@app.route('/$ROUTE$', methods=['$METHODS$'])
@login_required
def $NAME$():
    $END$
    return render_template('$TEMPLATE$')
```

## External Tools

### Add Python Formatter (Black)

1. Install Black: `pip install black`
2. **File → Settings → Tools → External Tools**
3. Click **+** and configure:
   - **Name**: Black
   - **Program**: `$PyInterpreterDirectory$/black`
   - **Arguments**: `$FilePath$`
   - **Working directory**: `$ProjectFileDir$`

### Add Linter (Flake8)

1. Install Flake8: `pip install flake8`
2. **File → Settings → Tools → External Tools**
3. Click **+** and configure:
   - **Name**: Flake8
   - **Program**: `$PyInterpreterDirectory$/flake8`
   - **Arguments**: `$FilePath$`
   - **Working directory**: `$ProjectFileDir$`

## Troubleshooting

### Virtual Environment Not Activating

1. Delete `venv` folder
2. **File → Settings → Project → Python Interpreter**
3. Create new virtual environment
4. Reinstall dependencies

### Module Not Found Errors

1. Verify virtual environment is selected
2. Check **File → Settings → Project → Python Interpreter**
3. Ensure all packages are installed
4. Try **File → Invalidate Caches / Restart**

### Flask Not Running

1. Check Run Configuration is correct
2. Verify `app.py` is set as script path
3. Check working directory is project root
4. Look for errors in Run panel

### Port Already in Use

1. Stop any running Flask instances
2. Or change port in `app.py`:
   ```python
   app.run(debug=True, port=5001, use_reloader=False)
   ```

## Tips for Efficient Development

### 1. Use TODO Comments

```python
# TODO: Add email notification feature
# FIXME: Handle timezone edge cases
# NOTE: This function is called by scheduler
```

View all TODOs: **View → Tool Windows → TODO**

### 2. Enable Auto-Save

**File → Settings → Appearance & Behavior → System Settings**
- Enable "Save files automatically"

### 3. Use Multiple Cursors

- **Alt+Click**: Add cursor
- **Alt+Shift+Click**: Add cursor in column mode
- **Ctrl+Alt+Shift+J**: Select all occurrences

### 4. Split Editor

- Right-click on file tab
- Select **Split Right** or **Split Down**
- Work on multiple files simultaneously

### 5. Use Bookmarks

- **F11**: Toggle bookmark
- **Shift+F11**: Show bookmarks
- **Ctrl+[0-9]**: Set numbered bookmark

## Recommended Plugins

1. **Rainbow Brackets**: Color-code brackets
2. **GitToolBox**: Enhanced Git integration
3. **Key Promoter X**: Learn shortcuts
4. **Markdown**: Better markdown support
5. **.ignore**: Manage .gitignore files

Install plugins:
**File → Settings → Plugins → Marketplace**

## Running Tests in PyCharm

1. Right-click on `test_app.py`
2. Select **Run 'test_app'**
3. View results in Run panel

## Debugging Tips

### Debug Flask Routes

1. Set breakpoint in route function
2. Start debugger (🐛 button)
3. Access the route in browser
4. PyCharm will pause at breakpoint

### Debug Templates

1. Set breakpoint in route that renders template
2. Inspect variables passed to template
3. Step through template rendering

### Debug JavaScript

1. Use browser DevTools (F12)
2. Set breakpoints in JavaScript files
3. PyCharm Professional can debug JavaScript directly

## Keyboard Shortcuts Cheat Sheet

Print this for quick reference:

| Action | Windows/Linux | macOS |
|--------|--------------|-------|
| Run | Shift+F10 | Ctrl+R |
| Debug | Shift+F9 | Ctrl+D |
| Find | Ctrl+F | Cmd+F |
| Replace | Ctrl+R | Cmd+R |
| Go to line | Ctrl+G | Cmd+L |
| Comment | Ctrl+/ | Cmd+/ |
| Duplicate line | Ctrl+D | Cmd+D |
| Delete line | Ctrl+Y | Cmd+Backspace |
| Format code | Ctrl+Alt+L | Cmd+Alt+L |
| Optimize imports | Ctrl+Alt+O | Ctrl+Alt+O |

## Getting Help

- **Help → Find Action**: Search for any action
- **Help → Keymap Reference**: View all shortcuts
- **Help → Productivity Guide**: See your usage stats

## Next Steps

1. ✅ Set up project in PyCharm
2. ✅ Install dependencies
3. ✅ Create run configuration
4. ✅ Run the application
5. 🚀 Start developing!

Happy coding with PyCharm! 🎉
