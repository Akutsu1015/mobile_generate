/**
 * Email generator module
 */

/**
 * Generate a random email address
 * @param {string} domain - Email domain
 * @param {string} style - Generation style ('random', 'name', 'numeric', 'mixed')
 * @returns {string} Generated email address
 */
function generateEmail(domain = 'example.com', style = 'random') {
    let localPart = '';

    switch (style) {
        case 'random':
            localPart = generateRandomLocal();
            break;

        case 'name':
            localPart = generateNameBasedLocal();
            break;

        case 'numeric':
            localPart = generateNumericLocal();
            break;

        case 'mixed':
            localPart = generateMixedLocal();
            break;

        default:
            localPart = generateRandomLocal();
    }

    // Ensure the local part is valid
    localPart = sanitizeLocalPart(localPart);

    return `${localPart}@${domain}`;
}

/**
 * Generate random alphanumeric local part
 * @returns {string} Random local part
 */
function generateRandomLocal() {
    const length = randomInt(6, 12);
    return randomString(length, 'abcdefghijklmnopqrstuvwxyz0123456789');
}

/**
 * Generate name-based local part (realistic)
 * @returns {string} Name-based local part
 */
function generateNameBasedLocal() {
    const firstName = randomChoice(firstNames);
    const lastName = randomChoice(lastNames);
    const separator = randomChoice(['.', '_', '-', '']);
    const addNumber = Math.random() > 0.6;

    let local = firstName + separator + lastName;

    if (addNumber) {
        local += randomInt(1, 999);
    }

    return local;
}

/**
 * Generate numeric local part
 * @returns {string} Numeric local part
 */
function generateNumericLocal() {
    const prefix = randomChoice(['user', 'email', 'contact', 'test']);
    const number = randomInt(1000, 999999);
    return prefix + number;
}

/**
 * Generate mixed style local part
 * @returns {string} Mixed local part
 */
function generateMixedLocal() {
    const styles = [
        () => {
            // Word + numbers
            const word = randomChoice(commonWords);
            const num = randomInt(10, 9999);
            return word + num;
        },
        () => {
            // Letter + numbers + letter
            const l1 = randomString(3, 'abcdefghijklmnopqrstuvwxyz');
            const num = randomInt(100, 999);
            const l2 = randomString(2, 'abcdefghijklmnopqrstuvwxyz');
            return l1 + num + l2;
        },
        () => {
            // First initial + lastname
            const initial = randomChoice(firstNames).charAt(0);
            const lastName = randomChoice(lastNames);
            const sep = randomChoice(['.', '_', '']);
            return initial + sep + lastName;
        },
        () => {
            // Firstname + year
            const firstName = randomChoice(firstNames);
            const year = randomInt(1970, 2005);
            return firstName + year;
        }
    ];

    const generator = randomChoice(styles);
    return generator();
}

/**
 * Sanitize local part to ensure it's valid
 * @param {string} localPart - Local part to sanitize
 * @returns {string} Sanitized local part
 */
function sanitizeLocalPart(localPart) {
    // Convert to lowercase
    localPart = localPart.toLowerCase();

    // Remove invalid characters (only allow alphanumeric, dots, underscores, hyphens)
    localPart = localPart.replace(/[^a-z0-9._-]/g, '');

    // Remove consecutive dots
    localPart = localPart.replace(/\.{2,}/g, '.');

    // Remove leading/trailing dots, underscores, or hyphens
    localPart = localPart.replace(/^[._-]+|[._-]+$/g, '');

    // Ensure minimum length
    if (localPart.length < 3) {
        localPart = localPart + randomString(3 - localPart.length);
    }

    // Ensure maximum length (64 characters max for local part)
    if (localPart.length > 64) {
        localPart = localPart.substring(0, 64);
    }

    return localPart;
}

/**
 * Validate domain format
 * @param {string} domain - Domain to validate
 * @returns {boolean} Valid or not
 */
function isValidDomain(domain) {
    const domainRegex = /^[a-zA-Z0-9][a-zA-Z0-9-]{0,61}[a-zA-Z0-9]?\.[a-zA-Z]{2,}$/;
    return domainRegex.test(domain);
}

/**
 * Generate multiple email addresses
 * @param {string} domain - Email domain
 * @param {string} style - Generation style
 * @param {number} count - Number of emails to generate
 * @returns {Array<string>} Array of email addresses
 */
function generateMultipleEmails(domain, style, count) {
    const emails = [];
    const seen = new Set();

    // Generate unique emails
    while (emails.length < count && emails.length < 1000) { // Safety limit
        const email = generateEmail(domain, style);
        if (!seen.has(email)) {
            seen.add(email);
            emails.push(email);
        }
    }

    return emails;
}

/**
 * Generate a temporary/disposable email
 * @returns {string} Disposable email address
 */
function generateDisposableEmail() {
    const disposableDomains = [
        'tempmail.com',
        'throwaway.email',
        'guerrillamail.com',
        '10minutemail.com',
        'temp-mail.org'
    ];

    const domain = randomChoice(disposableDomains);
    return generateEmail(domain, 'random');
}

/**
 * Generate a professional-looking email
 * @param {string} domain - Company domain
 * @returns {string} Professional email address
 */
function generateProfessionalEmail(domain = 'company.com') {
    const firstName = randomChoice(firstNames);
    const lastName = randomChoice(lastNames);
    const formats = [
        `${firstName}.${lastName}`,
        `${firstName}${lastName}`,
        `${firstName.charAt(0)}${lastName}`,
        `${firstName}.${lastName.charAt(0)}`,
        `${firstName}_${lastName}`
    ];

    const localPart = randomChoice(formats);
    return `${sanitizeLocalPart(localPart)}@${domain}`;
}

/**
 * Parse email into components
 * @param {string} email - Email address to parse
 * @returns {object} Email components {local, domain, isValid}
 */
function parseEmail(email) {
    const parts = email.split('@');

    if (parts.length !== 2) {
        return { local: '', domain: '', isValid: false };
    }

    const [local, domain] = parts;

    return {
        local: local,
        domain: domain,
        isValid: isValidEmail(email)
    };
}

/**
 * Get common email domains
 * @returns {Array<string>} Array of common domains
 */
function getCommonDomains() {
    return [
        'gmail.com',
        'yahoo.com',
        'outlook.com',
        'hotmail.com',
        'icloud.com',
        'protonmail.com',
        'mail.com',
        'aol.com',
        'example.com',
        'test.com'
    ];
}

/**
 * Suggest alternative emails based on a base email
 * @param {string} baseEmail - Base email to create variations from
 * @param {number} count - Number of suggestions
 * @returns {Array<string>} Array of suggested emails
 */
function suggestAlternativeEmails(baseEmail, count = 5) {
    const parsed = parseEmail(baseEmail);
    if (!parsed.isValid) {
        return [];
    }

    const suggestions = [];
    const { local, domain } = parsed;

    for (let i = 1; i <= count; i++) {
        const alternatives = [
            `${local}${i}@${domain}`,
            `${local}.${i}@${domain}`,
            `${local}_${i}@${domain}`,
            `${local}${randomInt(10, 99)}@${domain}`
        ];

        suggestions.push(randomChoice(alternatives));
    }

    return [...new Set(suggestions)].slice(0, count);
}
