/**
 * Utility functions for the application
 */

/**
 * Generate a random integer between min and max (inclusive)
 * @param {number} min - Minimum value
 * @param {number} max - Maximum value
 * @returns {number} Random integer
 */
function randomInt(min, max) {
    return Math.floor(Math.random() * (max - min + 1)) + min;
}

/**
 * Generate a random string of specified length
 * @param {number} length - Length of the string
 * @param {string} chars - Characters to use (default: alphanumeric)
 * @returns {string} Random string
 */
function randomString(length, chars = 'abcdefghijklmnopqrstuvwxyz0123456789') {
    let result = '';
    for (let i = 0; i < length; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    return result;
}

/**
 * Get a random element from an array
 * @param {Array} array - Array to pick from
 * @returns {*} Random element
 */
function randomChoice(array) {
    return array[Math.floor(Math.random() * array.length)];
}

/**
 * Show a toast notification
 * @param {string} message - Message to display
 * @param {string} type - Type of notification ('success' or 'error')
 */
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

/**
 * Copy text to clipboard
 * @param {string} text - Text to copy
 * @returns {Promise<boolean>} Success status
 */
async function copyToClipboard(text) {
    try {
        await navigator.clipboard.writeText(text);
        return true;
    } catch (err) {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        textArea.style.position = 'fixed';
        textArea.style.left = '-999999px';
        document.body.appendChild(textArea);
        textArea.select();

        try {
            document.execCommand('copy');
            document.body.removeChild(textArea);
            return true;
        } catch (err) {
            document.body.removeChild(textArea);
            return false;
        }
    }
}

/**
 * Validate email format
 * @param {string} email - Email to validate
 * @returns {boolean} Valid or not
 */
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Sanitize input to prevent XSS
 * @param {string} input - Input to sanitize
 * @returns {string} Sanitized input
 */
function sanitizeInput(input) {
    const div = document.createElement('div');
    div.textContent = input;
    return div.innerHTML;
}

/**
 * Format phone number with separators
 * @param {string} number - Raw phone number
 * @param {string} separator - Separator character
 * @param {number} groupSize - Size of each group
 * @returns {string} Formatted phone number
 */
function formatWithSeparator(number, separator = ' ', groupSize = 2) {
    const groups = [];
    for (let i = 0; i < number.length; i += groupSize) {
        groups.push(number.slice(i, i + groupSize));
    }
    return groups.join(separator);
}

/**
 * Debounce function to limit execution rate
 * @param {Function} func - Function to debounce
 * @param {number} wait - Wait time in milliseconds
 * @returns {Function} Debounced function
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

// Common data arrays
const firstNames = [
    'jean', 'marie', 'pierre', 'sophie', 'nicolas', 'julie',
    'alexandre', 'camille', 'thomas', 'laura', 'david', 'emma',
    'lucas', 'lea', 'antoine', 'chloe', 'maxime', 'sarah',
    'michael', 'emily', 'daniel', 'anna', 'john', 'jane'
];

const lastNames = [
    'martin', 'bernard', 'dubois', 'thomas', 'robert', 'petit',
    'durand', 'leroy', 'moreau', 'simon', 'laurent', 'lefebvre',
    'michel', 'garcia', 'david', 'bertrand', 'roux', 'vincent',
    'smith', 'johnson', 'williams', 'brown', 'jones', 'miller'
];

const commonWords = [
    'test', 'user', 'demo', 'admin', 'contact', 'info',
    'support', 'hello', 'world', 'sample', 'example', 'random'
];
