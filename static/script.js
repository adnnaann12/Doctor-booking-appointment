// ========================================
// Patient Registration System - JavaScript
// ========================================

// Initialize when document is loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('Patient Registration System loaded');
    
    // Auto-hide alerts after 5 seconds
    autoHideAlerts();
    
    // Handle form validations
    setupFormValidations();
    
    // Enable tooltips if Bootstrap is available
    setupTooltips();
});

/**
 * Auto-hide success/info alerts after 5 seconds
 */
function autoHideAlerts() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        // Only auto-hide success and info alerts
        if (alert.classList.contains('alert-success') || alert.classList.contains('alert-info')) {
            setTimeout(() => {
                const closeBtn = alert.querySelector('.btn-close');
                if (closeBtn) {
                    closeBtn.click();
                }
            }, 5000); // 5 seconds
        }
    });
}

/**
 * Setup form validations
 */
function setupFormValidations() {
    // Form validation for registration
    const registrationForm = document.getElementById('registrationForm');
    if (registrationForm) {
        registrationForm.addEventListener('submit', validateRegistrationForm);
    }
    
    // Form validation for edit
    const editForm = document.getElementById('editForm');
    if (editForm) {
        editForm.addEventListener('submit', validateRegistrationForm);
    }
    
    // Search form
    const searchForm = document.getElementById('searchForm');
    if (searchForm) {
        searchForm.addEventListener('submit', validateSearchForm);
    }
}

/**
 * Validate registration form data
 */
function validateRegistrationForm(e) {
    let isValid = true;
    const errors = [];
    
    // Get form fields
    const name = document.getElementById('name');
    const age = document.getElementById('age');
    const gender = document.getElementById('gender');
    const phone = document.getElementById('phone');
    const disease = document.getElementById('disease');
    const address = document.getElementById('address');
    
    // Validate name (not empty, min 3 characters)
    if (!name.value.trim()) {
        errors.push('Name is required');
        isValid = false;
    } else if (name.value.trim().length < 3) {
        errors.push('Name must be at least 3 characters');
        isValid = false;
    }
    
    // Validate age (number between 1-150)
    if (!age.value.trim()) {
        errors.push('Age is required');
        isValid = false;
    } else {
        const ageNum = parseInt(age.value);
        if (isNaN(ageNum) || ageNum < 1 || ageNum > 150) {
            errors.push('Age must be a number between 1 and 150');
            isValid = false;
        }
    }
    
    // Validate gender
    if (!gender.value.trim()) {
        errors.push('Gender is required');
        isValid = false;
    }
    
    // Validate phone
    if (!phone.value.trim()) {
        errors.push('Phone number is required');
        isValid = false;
    } else {
        const phoneDigits = phone.value.replace(/\D/g, '');
        if (phoneDigits.length < 10 || phoneDigits.length > 15) {
            errors.push('Phone number must be 10-15 digits');
            isValid = false;
        }
    }
    
    // Validate disease
    if (!disease.value.trim()) {
        errors.push('Disease/Condition is required');
        isValid = false;
    }
    
    // Validate address
    if (!address.value.trim()) {
        errors.push('Address is required');
        isValid = false;
    } else if (address.value.trim().length < 5) {
        errors.push('Address must be at least 5 characters');
        isValid = false;
    }
    
    // If validation fails, show errors and prevent submission
    if (!isValid) {
        e.preventDefault();
        showErrorAlert(errors);
    }
    
    return isValid;
}

/**
 * Validate search form
 */
function validateSearchForm(e) {
    const searchQuery = document.querySelector('input[name="search_query"]');
    
    if (!searchQuery.value.trim()) {
        e.preventDefault();
        alert('Please enter a search term');
        return false;
    }
    
    return true;
}

/**
 * Show error alert with multiple messages
 */
function showErrorAlert(errors) {
    let errorMessage = 'Please fix the following errors:\n\n';
    errors.forEach((error, index) => {
        errorMessage += (index + 1) + '. ' + error + '\n';
    });
    alert(errorMessage);
}

/**
 * Setup Bootstrap tooltips
 */
function setupTooltips() {
    // Check if Bootstrap tooltips are available
    if (typeof bootstrap !== 'undefined') {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
}

/**
 * Format phone number while typing
 */
function formatPhoneNumber(input) {
    let value = input.value.replace(/\D/g, '');
    
    if (value.length > 15) {
        value = value.slice(0, 15);
    }
    
    input.value = value;
}

/**
 * Confirm deletion before removing record
 */
function confirmDelete(patientName) {
    return confirm(`Are you sure you want to delete "${patientName}"? This action cannot be undone.`);
}

/**
 * Print patient details
 */
function printPatientDetails() {
    if (window.print) {
        window.print();
    } else {
        alert('Print functionality is not supported in your browser');
    }
}

/**
 * Export table to CSV
 */
function exportTableToCSV(filename = 'patients.csv') {
    const table = document.querySelector('table');
    if (!table) {
        alert('No table found to export');
        return;
    }
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach((row, index) => {
        const cols = row.querySelectorAll('td, th');
        let rowData = [];
        
        cols.forEach((col, colIndex) => {
            // Skip action column
            if (colIndex < cols.length - 1) {
                rowData.push('"' + col.innerText.replace(/"/g, '""') + '"');
            }
        });
        
        csv.push(rowData.join(','));
    });
    
    downloadCSV(csv.join('\n'), filename);
}

/**
 * Download CSV file
 */
function downloadCSV(csv, filename) {
    const csvFile = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(csvFile);
    
    link.setAttribute('href', url);
    link.setAttribute('download', filename);
    link.style.visibility = 'hidden';
    
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

/**
 * Add loading state to buttons
 */
function addLoadingState(button) {
    button.disabled = true;
    const originalText = button.innerHTML;
    button.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
    
    return {
        restore: function() {
            button.disabled = false;
            button.innerHTML = originalText;
        }
    };
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const alertClass = type === 'error' ? 'alert-danger' : `alert-${type}`;
    const alertHTML = `
        <div class="alert ${alertClass} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    const container = document.querySelector('main');
    if (container) {
        const alertDiv = document.createElement('div');
        alertDiv.innerHTML = alertHTML;
        container.insertBefore(alertDiv.firstChild, container.firstChild);
    }
}

/**
 * Get query parameter from URL
 */
function getQueryParam(param) {
    const params = new URLSearchParams(window.location.search);
    return params.get(param);
}

/**
 * Format date to readable format
 */
function formatDate(dateString) {
    const options = {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', options);
}

/**
 * Debounce function for search optimization
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Log application info
 */
function logAppInfo() {
    console.log('%c Patient Registration System ', 'background: #007bff; color: white; font-size: 14px; padding: 5px 10px; border-radius: 3px;');
    console.log('Version: 1.0.0');
    console.log('Built with: Flask, MongoDB, Bootstrap 5');
    console.log('© 2026 Healthcare System');
}

// Log app info on page load
logAppInfo();

// Export functions for global use
window.patientApp = {
    formatPhoneNumber,
    confirmDelete,
    printPatientDetails,
    exportTableToCSV,
    addLoadingState,
    showToast,
    getQueryParam,
    formatDate,
    debounce
};
