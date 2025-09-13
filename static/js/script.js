// Basic functionality for the movie review system
document.addEventListener('DOMContentLoaded', function() {
    // Search functionality
    const searchForm = document.querySelector('.search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            const searchInput = this.querySelector('input[name="search"]');
            if (!searchInput.value.trim()) {
                e.preventDefault();
                alert('Please enter a search term');
            }
        });
    }
    
    // Movie filtering
    const filterForms = document.querySelectorAll('.filter-form');
    filterForms.forEach(form => {
        form.addEventListener('change', function() {
            this.submit();
        });
    });
    
    // Booking form validation
    const bookingForm = document.getElementById('booking-form');
    if (bookingForm) {
        bookingForm.addEventListener('submit', function(e) {
            const quantity = parseInt(this.querySelector('input[name="quantity"]').value);
            const showTime = this.querySelector('input[name="show_time"]').value;
            
            if (quantity < 1 || quantity > 10) {
                e.preventDefault();
                alert('Please select between 1 and 10 tickets');
                return;
            }
            
            if (!showTime) {
                e.preventDefault();
                alert('Please select a show time');
                return;
            }
        });
    }
});