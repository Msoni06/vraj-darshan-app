// Calendar JavaScript for Vraj Darshan

let currentMonth = new Date().getMonth();
let currentYear = new Date().getFullYear();

// Render calendar for given month and year
function renderCalendar(month, year) {
    currentMonth = month;
    currentYear = year;
    
    const calendarDiv = document.getElementById('calendar');
    const titleElement = document.getElementById('calendarTitle');
    
    if (!calendarDiv) return;
    
    // Update title
    const monthNames = ['January', 'February', 'March', 'April', 'May', 'June',
                       'July', 'August', 'September', 'October', 'November', 'December'];
    titleElement.textContent = `${monthNames[month]} ${year}`;
    
    // Clear calendar
    calendarDiv.innerHTML = '';
    
    // Create calendar header (day names)
    const dayNames = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    dayNames.forEach(day => {
        const dayHeader = document.createElement('div');
        dayHeader.className = 'calendar-day-header';
        dayHeader.textContent = day;
        calendarDiv.appendChild(dayHeader);
    });
    
    // Get first day of month and number of days
    const firstDay = new Date(year, month, 1).getDay();
    const daysInMonth = new Date(year, month + 1, 0).getDate();
    
    // Add empty cells for days before month starts
    for (let i = 0; i < firstDay; i++) {
        const emptyCell = document.createElement('div');
        emptyCell.className = 'calendar-day empty';
        calendarDiv.appendChild(emptyCell);
    }
    
    // Fetch events for this month
    fetch('/events/search')
        .then(response => response.json())
        .then(events => {
            // Create map of dates with events
            const eventsByDate = {};
            events.forEach(event => {
                const eventDate = new Date(event.date);
                if (eventDate.getMonth() === month && eventDate.getFullYear() === year) {
                    if (!eventsByDate[event.date]) {
                        eventsByDate[event.date] = [];
                    }
                    eventsByDate[event.date].push(event);
                }
            });
            
            // Add day cells
            for (let day = 1; day <= daysInMonth; day++) {
                const dayCell = document.createElement('div');
                dayCell.className = 'calendar-day';
                
                // Format date as YYYY-MM-DD
                const dateStr = `${year}-${String(month + 1).padStart(2, '0')}-${String(day).padStart(2, '0')}`;
                
                // Create day number element
                const dayNumber = document.createElement('div');
                dayNumber.className = 'day-number';
                dayNumber.textContent = day;
                dayCell.appendChild(dayNumber);
                
                // Check if this date has events
                if (eventsByDate[dateStr]) {
                    dayCell.classList.add('has-events');
                    dayCell.style.cursor = 'pointer';
                    dayCell.addEventListener('click', () => loadEventsForDate(dateStr));
                    
                    // Create events container
                    const eventsContainer = document.createElement('div');
                    eventsContainer.className = 'event-names';
                    
                    // Add event names (limit to 3 to avoid overflow)
                    const eventsToShow = eventsByDate[dateStr].slice(0, 3);
                    eventsToShow.forEach(event => {
                        const eventName = document.createElement('div');
                        eventName.className = 'event-name';
                        eventName.textContent = event.name;
                        eventName.title = event.name; // Tooltip for full name
                        eventsContainer.appendChild(eventName);
                    });
                    
                    // If more than 3 events, show count
                    if (eventsByDate[dateStr].length > 3) {
                        const moreEvents = document.createElement('div');
                        moreEvents.className = 'event-name more-events';
                        moreEvents.textContent = `+${eventsByDate[dateStr].length - 3} more`;
                        eventsContainer.appendChild(moreEvents);
                    }
                    
                    dayCell.appendChild(eventsContainer);
                }
                
                calendarDiv.appendChild(dayCell);
            }
        })
        .catch(error => {
            console.error('Error loading events:', error);
        });
}

// Load events for a specific date
function loadEventsForDate(date) {
    fetch(`/calendar/events/${date}`)
        .then(response => response.json())
        .then(events => {
            showEventModal(date, events);
        })
        .catch(error => {
            console.error('Error loading events for date:', error);
        });
}

// Show modal with events for a date
function showEventModal(date, events) {
    const modal = new bootstrap.Modal(document.getElementById('eventModal'));
    const modalDate = document.getElementById('modalDate');
    const modalBody = document.getElementById('modalBody');
    
    // Format date for display
    const dateObj = new Date(date + 'T00:00:00');
    const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    modalDate.textContent = dateObj.toLocaleDateString('en-IN', options);
    
    // Clear previous content
    modalBody.innerHTML = '';
    
    if (events.length === 0) {
        modalBody.innerHTML = '<p class="text-muted">No events on this date.</p>';
    } else {
        events.forEach(event => {
            const eventCard = document.createElement('div');
            eventCard.className = 'card mb-3';
            eventCard.innerHTML = `
                <div class="card-body">
                    <h5 class="card-title">${event.name}</h5>
                    <p class="mb-2">
                        <i class="bi bi-clock text-primary"></i>
                        <strong>Time:</strong> ${event.time}
                    </p>
                    ${event.address ? `
                    <p class="mb-2">
                        <i class="bi bi-geo-alt text-primary"></i>
                        <strong>Address:</strong> ${event.address}
                    </p>
                    ` : ''}
                    ${event.note ? `
                    <p class="mb-2">
                        <i class="bi bi-sticky text-primary"></i>
                        <strong>Note:</strong> ${event.note}
                    </p>
                    ` : ''}
                    <p class="mb-0 text-muted small">
                        <i class="bi bi-person"></i>
                        Created by: ${event.created_by}
                    </p>
                </div>
            `;
            modalBody.appendChild(eventCard);
        });
    }
    
    modal.show();
}

// Navigate to previous/next month
function navigateMonth(direction) {
    currentMonth += direction;
    
    if (currentMonth < 0) {
        currentMonth = 11;
        currentYear--;
    } else if (currentMonth > 11) {
        currentMonth = 0;
        currentYear++;
    }
    
    renderCalendar(currentMonth, currentYear);
}
