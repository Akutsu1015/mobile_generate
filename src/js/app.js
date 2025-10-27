/**
 * Main application file
 * Handles UI interactions and coordinates between modules
 */

// DOM elements
let elements = {};

/**
 * Initialize the application
 */
function init() {
    // Cache DOM elements
    cacheElements();

    // Setup event listeners
    setupEventListeners();

    // Show initial message
    console.log('Application initialized successfully');
}

/**
 * Cache all DOM elements
 */
function cacheElements() {
    elements = {
        // Phone generator elements
        phoneCountry: document.getElementById('phone-country'),
        phoneFormat: document.getElementById('phone-format'),
        phoneCount: document.getElementById('phone-count'),
        generatePhoneBtn: document.getElementById('generate-phone-btn'),
        copyPhoneBtn: document.getElementById('copy-phone-btn'),
        phoneOutput: document.getElementById('phone-output'),

        // Email generator elements
        emailDomain: document.getElementById('email-domain'),
        customDomainGroup: document.getElementById('custom-domain-group'),
        customDomain: document.getElementById('custom-domain'),
        emailStyle: document.getElementById('email-style'),
        emailCount: document.getElementById('email-count'),
        generateEmailBtn: document.getElementById('generate-email-btn'),
        copyEmailBtn: document.getElementById('copy-email-btn'),
        emailOutput: document.getElementById('email-output')
    };
}

/**
 * Setup all event listeners
 */
function setupEventListeners() {
    // Phone generator events
    elements.generatePhoneBtn.addEventListener('click', handleGeneratePhone);
    elements.copyPhoneBtn.addEventListener('click', () => handleCopy('phone'));

    // Email generator events
    elements.generateEmailBtn.addEventListener('click', handleGenerateEmail);
    elements.copyEmailBtn.addEventListener('click', () => handleCopy('email'));

    // Show/hide custom domain input
    elements.emailDomain.addEventListener('change', handleDomainChange);

    // Input validation
    elements.phoneCount.addEventListener('input', () => validateCount(elements.phoneCount));
    elements.emailCount.addEventListener('input', () => validateCount(elements.emailCount));

    // Click on individual result to copy
    elements.phoneOutput.addEventListener('click', handleResultClick);
    elements.emailOutput.addEventListener('click', handleResultClick);
}

/**
 * Handle phone number generation
 */
function handleGeneratePhone() {
    const country = elements.phoneCountry.value;
    const format = elements.phoneFormat.value;
    const count = parseInt(elements.phoneCount.value);

    // Validate input
    if (!count || count < 1 || count > 50) {
        showToast('Veuillez entrer un nombre entre 1 et 50', 'error');
        return;
    }

    // Show loading state
    setLoadingState(elements.generatePhoneBtn, true);

    try {
        // Generate phone numbers
        const numbers = generateMultiplePhoneNumbers(country, format, count);

        // Display results
        displayResults(elements.phoneOutput, numbers);

        showToast(`${numbers.length} numéro(s) généré(s) avec succès!`, 'success');
    } catch (error) {
        console.error('Error generating phone numbers:', error);
        showToast('Erreur lors de la génération des numéros', 'error');
    } finally {
        setLoadingState(elements.generatePhoneBtn, false);
    }
}

/**
 * Handle email generation
 */
function handleGenerateEmail() {
    let domain = elements.emailDomain.value;
    const style = elements.emailStyle.value;
    const count = parseInt(elements.emailCount.value);

    // Handle custom domain
    if (domain === 'custom') {
        domain = elements.customDomain.value.trim();
        if (!domain) {
            showToast('Veuillez entrer un domaine personnalisé', 'error');
            return;
        }
        if (!isValidDomain(domain)) {
            showToast('Format de domaine invalide', 'error');
            return;
        }
    }

    // Validate input
    if (!count || count < 1 || count > 50) {
        showToast('Veuillez entrer un nombre entre 1 et 50', 'error');
        return;
    }

    // Show loading state
    setLoadingState(elements.generateEmailBtn, true);

    try {
        // Generate emails
        const emails = generateMultipleEmails(domain, style, count);

        // Display results
        displayResults(elements.emailOutput, emails);

        showToast(`${emails.length} email(s) généré(s) avec succès!`, 'success');
    } catch (error) {
        console.error('Error generating emails:', error);
        showToast('Erreur lors de la génération des emails', 'error');
    } finally {
        setLoadingState(elements.generateEmailBtn, false);
    }
}

/**
 * Handle domain selection change
 */
function handleDomainChange() {
    const isCustom = elements.emailDomain.value === 'custom';
    elements.customDomainGroup.style.display = isCustom ? 'flex' : 'none';

    if (isCustom) {
        elements.customDomain.focus();
    }
}

/**
 * Display results in the output box
 * @param {HTMLElement} outputElement - Output container
 * @param {Array<string>} results - Array of results to display
 */
function displayResults(outputElement, results) {
    // Clear previous results
    outputElement.innerHTML = '';

    // Add each result
    results.forEach((result, index) => {
        const div = document.createElement('div');
        div.textContent = result;
        div.dataset.value = result;
        div.dataset.index = index;
        div.title = 'Cliquer pour copier';
        outputElement.appendChild(div);
    });
}

/**
 * Handle copying all results
 * @param {string} type - Type of results ('phone' or 'email')
 */
async function handleCopy(type) {
    const outputElement = type === 'phone' ? elements.phoneOutput : elements.emailOutput;
    const results = Array.from(outputElement.children).map(child => child.textContent);

    if (results.length === 0) {
        showToast('Aucun résultat à copier', 'error');
        return;
    }

    const text = results.join('\n');
    const success = await copyToClipboard(text);

    if (success) {
        showToast(`${results.length} résultat(s) copié(s)!`, 'success');
    } else {
        showToast('Erreur lors de la copie', 'error');
    }
}

/**
 * Handle clicking on individual result
 * @param {Event} event - Click event
 */
async function handleResultClick(event) {
    const target = event.target;

    if (target.dataset.value) {
        const value = target.dataset.value;
        const success = await copyToClipboard(value);

        if (success) {
            // Visual feedback
            target.style.background = 'rgba(16, 185, 129, 0.2)';
            setTimeout(() => {
                target.style.background = '';
            }, 500);

            showToast('Copié dans le presse-papier!', 'success');
        } else {
            showToast('Erreur lors de la copie', 'error');
        }
    }
}

/**
 * Validate count input
 * @param {HTMLInputElement} input - Input element
 */
function validateCount(input) {
    let value = parseInt(input.value);

    if (isNaN(value) || value < 1) {
        input.value = 1;
    } else if (value > 50) {
        input.value = 50;
        showToast('Maximum 50 résultats', 'error');
    }
}

/**
 * Set loading state for a button
 * @param {HTMLButtonElement} button - Button element
 * @param {boolean} loading - Loading state
 */
function setLoadingState(button, loading) {
    if (loading) {
        button.classList.add('loading');
        button.disabled = true;
    } else {
        button.classList.remove('loading');
        button.disabled = false;
    }
}

/**
 * Handle keyboard shortcuts
 * @param {KeyboardEvent} event - Keyboard event
 */
function handleKeyboardShortcuts(event) {
    // Ctrl/Cmd + Enter to generate
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
        const activeElement = document.activeElement;

        if (activeElement.closest('#phone-section')) {
            handleGeneratePhone();
        } else if (activeElement.closest('#email-section')) {
            handleGenerateEmail();
        }
    }
}

// Add keyboard shortcut listener
document.addEventListener('keydown', handleKeyboardShortcuts);

// Initialize application when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}

// Export functions for testing (if needed)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        init,
        handleGeneratePhone,
        handleGenerateEmail,
        displayResults,
        validateCount
    };
}
