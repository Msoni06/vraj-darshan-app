// Notification handling for Vraj Darshan

// Check if browser supports notifications
function checkNotificationSupport() {
    return 'Notification' in window;
}

// Request notification permission from user
function requestNotificationPermission() {
    if (checkNotificationSupport() && Notification.permission === 'default') {
        Notification.requestPermission().then(permission => {
            if (permission === 'granted') {
                showToast('Notifications enabled!', 'success');
            }
        });
    }
}

// Send browser notification
function sendBrowserNotification(title, body) {
    if (!checkNotificationSupport()) {
        return false;
    }
    
    if (Notification.permission === 'granted') {
        new Notification(title, {
            body: body,
            icon: '/static/images/icon.png',
            badge: '/static/images/badge.png'
        });
        return true;
    }
    
    return false;
}

// Show in-app toast notification as fallback
function showInAppNotification(message) {
    showToast(message, 'info');
}

// Poll for pending reminders
function pollForReminders() {
    fetch('/api/reminders')
        .then(response => response.json())
        .then(events => {
            events.forEach(event => {
                const message = `Reminder: ${event.name} on ${event.date} at ${event.time}`;
                
                // Try browser notification first
                if (!sendBrowserNotification('Event Reminder', message)) {
                    // Fall back to in-app notification
                    showInAppNotification(message);
                }
            });
        })
        .catch(error => {
            console.error('Error fetching reminders:', error);
        });
}

// Initialize notification polling
document.addEventListener('DOMContentLoaded', function() {
    // Request permission on first load
    if (checkNotificationSupport() && Notification.permission === 'default') {
        setTimeout(requestNotificationPermission, 2000);
    }
    
    // Poll for reminders every 30 seconds
    setInterval(pollForReminders, 30000);
    
    // Initial check
    pollForReminders();
});
