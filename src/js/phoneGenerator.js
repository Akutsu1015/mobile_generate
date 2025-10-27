/**
 * Phone number generator module
 */

// Country configurations with their phone number formats
const phoneCountries = {
    FR: {
        name: 'France',
        code: '+33',
        format: {
            length: 9,
            prefix: ['6', '7'],  // Mobile prefixes
            pattern: 'XX XX XX XX XX'
        }
    },
    US: {
        name: 'États-Unis',
        code: '+1',
        format: {
            length: 10,
            prefix: null,
            pattern: 'XXX XXX XXXX',
            areaCode: true
        }
    },
    UK: {
        name: 'Royaume-Uni',
        code: '+44',
        format: {
            length: 10,
            prefix: ['7'],  // Mobile prefix
            pattern: 'XXXX XXX XXX'
        }
    },
    DE: {
        name: 'Allemagne',
        code: '+49',
        format: {
            length: 10,
            prefix: ['15', '16', '17'],  // Mobile prefixes
            pattern: 'XXX XXXXXXX'
        }
    },
    ES: {
        name: 'Espagne',
        code: '+34',
        format: {
            length: 9,
            prefix: ['6', '7'],  // Mobile prefixes
            pattern: 'XXX XX XX XX'
        }
    },
    IT: {
        name: 'Italie',
        code: '+39',
        format: {
            length: 10,
            prefix: ['3'],  // Mobile prefix
            pattern: 'XXX XXX XXXX'
        }
    },
    CA: {
        name: 'Canada',
        code: '+1',
        format: {
            length: 10,
            prefix: null,
            pattern: 'XXX XXX XXXX',
            areaCode: true
        }
    },
    BE: {
        name: 'Belgique',
        code: '+32',
        format: {
            length: 9,
            prefix: ['4'],  // Mobile prefix
            pattern: 'XXX XX XX XX'
        }
    },
    CH: {
        name: 'Suisse',
        code: '+41',
        format: {
            length: 9,
            prefix: ['7'],  // Mobile prefix
            pattern: 'XX XXX XX XX'
        }
    }
};

/**
 * Generate a valid phone number for a specific country
 * @param {string} countryCode - Country code (e.g., 'FR', 'US')
 * @param {string} format - Format type ('international', 'national', 'plain')
 * @returns {string} Generated phone number
 */
function generatePhoneNumber(countryCode = 'FR', format = 'international') {
    const country = phoneCountries[countryCode];
    if (!country) {
        throw new Error(`Country code ${countryCode} not supported`);
    }

    let number = '';

    // Generate number based on country format
    if (country.format.prefix) {
        // Use a specific prefix
        const prefix = randomChoice(country.format.prefix);
        number += prefix;

        // Generate remaining digits
        const remainingLength = country.format.length - prefix.length;
        for (let i = 0; i < remainingLength; i++) {
            number += randomInt(0, 9);
        }
    } else {
        // Generate all digits randomly
        for (let i = 0; i < country.format.length; i++) {
            // First digit should not be 0 for area codes
            if (i === 0 && country.format.areaCode) {
                number += randomInt(2, 9);
            } else {
                number += randomInt(0, 9);
            }
        }
    }

    // Format the number based on requested format
    return formatPhoneNumber(number, country, format);
}

/**
 * Format a phone number according to the specified format
 * @param {string} number - Raw phone number
 * @param {object} country - Country configuration
 * @param {string} format - Format type
 * @returns {string} Formatted phone number
 */
function formatPhoneNumber(number, country, format) {
    switch (format) {
        case 'international':
            return formatInternational(number, country);

        case 'national':
            return formatNational(number, country);

        case 'plain':
            return country.code.replace('+', '') + number;

        default:
            return formatInternational(number, country);
    }
}

/**
 * Format phone number in international format
 * @param {string} number - Raw phone number
 * @param {object} country - Country configuration
 * @returns {string} Formatted phone number
 */
function formatInternational(number, country) {
    let formatted = country.code + ' ';
    const pattern = country.format.pattern;
    let numIndex = 0;

    for (let i = 0; i < pattern.length; i++) {
        if (pattern[i] === 'X') {
            formatted += number[numIndex];
            numIndex++;
        } else {
            formatted += pattern[i];
        }
    }

    return formatted;
}

/**
 * Format phone number in national format
 * @param {string} number - Raw phone number
 * @param {object} country - Country configuration
 * @returns {string} Formatted phone number
 */
function formatNational(number, country) {
    let formatted = '';
    const pattern = country.format.pattern;
    let numIndex = 0;

    // For France, add leading 0
    if (country.code === '+33') {
        formatted = '0';
    }

    for (let i = 0; i < pattern.length; i++) {
        if (pattern[i] === 'X') {
            formatted += number[numIndex];
            numIndex++;
        } else {
            formatted += pattern[i];
        }
    }

    return formatted;
}

/**
 * Generate multiple phone numbers
 * @param {string} countryCode - Country code
 * @param {string} format - Format type
 * @param {number} count - Number of phone numbers to generate
 * @returns {Array<string>} Array of phone numbers
 */
function generateMultiplePhoneNumbers(countryCode, format, count) {
    const numbers = [];
    const seen = new Set();

    // Generate unique phone numbers
    while (numbers.length < count && numbers.length < 1000) { // Safety limit
        const number = generatePhoneNumber(countryCode, format);
        if (!seen.has(number)) {
            seen.add(number);
            numbers.push(number);
        }
    }

    return numbers;
}

/**
 * Validate a phone number format
 * @param {string} phoneNumber - Phone number to validate
 * @param {string} countryCode - Country code
 * @returns {boolean} Valid or not
 */
function isValidPhoneNumber(phoneNumber, countryCode) {
    const country = phoneCountries[countryCode];
    if (!country) return false;

    // Remove all non-digit characters
    const digits = phoneNumber.replace(/\D/g, '');

    // Check if it starts with country code
    const countryCodeDigits = country.code.replace('+', '');

    if (digits.startsWith(countryCodeDigits)) {
        const localNumber = digits.slice(countryCodeDigits.length);
        return localNumber.length === country.format.length;
    }

    // Check national format
    return digits.length === country.format.length ||
           digits.length === country.format.length + 1; // +1 for leading 0
}

/**
 * Get list of supported countries
 * @returns {Array<object>} Array of country info
 */
function getSupportedCountries() {
    return Object.keys(phoneCountries).map(code => ({
        code: code,
        name: phoneCountries[code].name,
        dialCode: phoneCountries[code].code
    }));
}
