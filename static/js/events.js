// Event management JavaScript for Vraj Darshan

// Validate event form before submission
function validateEventForm() {
    const dateInput = document.getElementById('date');
    const timeInput = document.getElementById('time');
    const noteInput = document.getElementById('note');
    const addressInput = document.getElementById('address');
    
    // Validate date (not from previous month)
    if (dateInput && !validateEventDate(dateInput.value)) {
        alert('Cannot book events from the previous calendar month.');
        return false;
    }
    
    // Validate time format
    if (timeInput && !validateTimeFormat(timeInput.value)) {
        alert('Invalid time format. Please use 12-hour format with AM/PM (e.g., 2:30 PM).');
        return false;
    }
    
    // Validate note length
    if (noteInput && noteInput.value.length > 500) {
        alert('Note must be 500 characters or less.');
        return false;
    }
    
    // Validate address length
    if (addressInput && addressInput.value.length > 250) {
        alert('Address must be 250 characters or less.');
        return false;
    }
    
    return true;
}

// Validate that date is not from previous month
function validateEventDate(dateStr) {
    if (!dateStr) return false;
    
    const eventDate = new Date(dateStr);
    const now = new Date();
    
    // Calculate previous month
    let prevMonth = now.getMonth() - 1;
    let prevYear = now.getFullYear();
    
    if (prevMonth < 0) {
        prevMonth = 11;
        prevYear--;
    }
    
    // Check if event is in previous month
    if (eventDate.getFullYear() === prevYear && eventDate.getMonth() === prevMonth) {
        return false;
    }
    
    // Check if event is before previous month
    if (eventDate.getFullYear() < prevYear) {
        return false;
    }
    if (eventDate.getFullYear() === prevYear && eventDate.getMonth() < prevMonth) {
        return false;
    }
    
    return true;
}

// Validate 12-hour time format with AM/PM
function validateTimeFormat(timeStr) {
    const pattern = /^(0?[1-9]|1[0-2]):[0-5][0-9]\s?(AM|PM|am|pm)$/;
    return pattern.test(timeStr);
}

// Search events (client-side filtering)
function searchEvents() {
    const searchInput = document.getElementById('searchInput');
    if (!searchInput) return;
    
    const query = searchInput.value.toLowerCase();
    const eventCards = document.querySelectorAll('.event-card');
    
    eventCards.forEach(card => {
        const text = card.textContent.toLowerCase();
        if (text.includes(query)) {
            card.closest('.col-md-6').style.display = '';
        } else {
            card.closest('.col-md-6').style.display = 'none';
        }
    });
}

// Filter events by type (upcoming/past)
function filterEvents() {
    const filterType = document.getElementById('filterType');
    if (!filterType) return;
    
    const type = filterType.value;
    const eventCards = document.querySelectorAll('.event-card');
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    eventCards.forEach(card => {
        const dateText = card.querySelector('.card-body p:nth-child(3)').textContent;
        const dateMatch = dateText.match(/\d{4}-\d{2}-\d{2}/);
        
        if (dateMatch) {
            const eventDate = new Date(dateMatch[0]);
            
            if (type === 'upcoming' && eventDate < today) {
                card.closest('.col-md-6').style.display = 'none';
            } else if (type === 'past' && eventDate >= today) {
                card.closest('.col-md-6').style.display = 'none';
            } else if (type === 'all') {
                card.closest('.col-md-6').style.display = '';
            }
        }
    });
}

// Export events
function exportEvents(format) {
    window.location.href = `/export/${format}`;
}

// Initialize event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Search functionality
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('input', searchEvents);
    }
    
    // Filter functionality
    const filterType = document.getElementById('filterType');
    if (filterType) {
        filterType.addEventListener('change', filterEvents);
    }
    
    // Clear filters
    const clearFilters = document.getElementById('clearFilters');
    if (clearFilters) {
        clearFilters.addEventListener('click', function() {
            if (searchInput) searchInput.value = '';
            if (filterType) filterType.value = 'all';
            
            // Show all events
            const eventCards = document.querySelectorAll('.event-card');
            eventCards.forEach(card => {
                card.closest('.col-md-6').style.display = '';
            });
        });
    }
});
