// SI prefixes
const SI_PREFIXES = {
    "k": 1e3,
    "M": 1e6,
    "G": 1e9,
    "T": 1e12,
    "P": 1e15,
    "E": 1e18,
    "Z": 1e21,
    "Y": 1e24,
    "m": 1e-3,
    "u": 1e-6,
    "n": 1e-9,
    "p": 1e-12,
    "f": 1e-15,
    "a": 1e-18,
    "z": 1e-21,
    "y": 1e-24
};

// IEC prefixes
const IEC_PREFIXES = {
    "K": 1024,          "Ki": 1024,
    "M": 1024 ** 2,     "Mi": 1024 ** 2,
    "G": 1024 ** 3,     "Gi": 1024 ** 3,
    "T": 1024 ** 4,     "Ti": 1024 ** 4,
    "P": 1024 ** 5,     "Pi": 1024 ** 5,
    "E": 1024 ** 6,     "Ei": 1024 ** 6,
    "Z": 1024 ** 7,     "Zi": 1024 ** 7,
    "Y": 1024 ** 8,     "Yi": 1024 ** 8
};

// getting prefix factor
function getPrefixFactor(prefix, system = "SI") {
    if (!prefix) return 1;

    if (system === "IEC") {
        return IEC_PREFIXES[prefix] || 1;
    }
    return SI_PREFIXES[prefix] || 1;
}

const UNIT_MATCHERS = [];

// Generic map for converting different bases (e.g. min -> s)
const BASE_CONVERSIONS = {
    "min": { target: "s", factor: 60 },
    "h":   { target: "s", factor: 3600 },
    "d":   { target: "s", factor: 86400 }
};

function splitUnit(fullUnitString) {
    if (!fullUnitString) return null;

    // Loop through all registered matchers
    for (const matcher of UNIT_MATCHERS) {
        // Test if the string ends with this pattern
        const match = fullUnitString.match(matcher.regex);
        
        if (match && (match.index + match[0].length === fullUnitString.length)) {
            const prefix = fullUnitString.slice(0, match.index);
            return { prefix: prefix, base: matcher.canonical };
        }
    }
    return null;
}

const metricConfig = {};

/**
 * Registers a new metric or updates an existing one.
 * @param {string} name - The metric key (e.g., "Power", "Energy")
 * @param {string} baseUnit - The base physical unit (e.g., "W", "J")
 * @param {string} targetPrefix - The desired output prefix (e.g., "k", "m", "")
 * @param {string} system - "SI" (1000) or "IEC" (1024)
 * @param {string|RegExp} [customRegex] - Optional regex string (e.g. "packets?")
 */
function registerMetric(name, baseUnit, targetPrefix = "", system = "SI", customRegex = null) {
    
    // 1. Save Config
    metricConfig[name] = {
        baseUnit: baseUnit,
        targetPrefix: targetPrefix,
        system: system
    };

    // 2. Prepare Regex
    let pattern;
    if (customRegex) {
        // Strip start anchor '^' if present, we need to match suffix
        let source = (customRegex instanceof RegExp) ? customRegex.source : customRegex;
        if (source.startsWith("^")) source = source.slice(1); 
        pattern = new RegExp(source + "$"); // Anchor to end
    } else {
        // Default: Match exact base unit string at end
        // Escape special regex chars if any (basic implementation)
        pattern = new RegExp(baseUnit + "$");
    }

    // 3. Register Matcher (Push to front to check newer/custom ones first?)
    // Actually, longer matches should strictly be checked first, but push works for now.
    UNIT_MATCHERS.push({
        canonical: baseUnit,
        regex: pattern
    });

    console.log(`Registered ${name}: ${baseUnit} [${system}]`);
}

// Function to parse and normalize a value string to canonical unit
function parseAndNormalize(valueStr, metricType) {
    if (!valueStr) return NaN;

    const match = String(valueStr).trim().match(/^([\d.,]+)\s*(\S*)$/);
    if (!match) return NaN;

    let [_, numStr, unitStr] = match;
    let val = parseFloat(numStr.replace(/,/g, ''));

    const config = metricConfig[metricType];
    if (!config) return val;

    const unitParts = splitUnit(unitStr);
    if (!unitParts) {
        // Last ditch effort: if unitStr matches the canonical base exactly
        if (unitStr === config.baseUnit) {
             return val * (1 / getPrefixFactor(config.targetPrefix, config.system));
        }
        return val;
    }

    // Base Conversion Logic
    let conversionFactor = 1;
    if (unitParts.base !== config.baseUnit) {
        const conversion = BASE_CONVERSIONS[unitParts.base];
        if (conversion && conversion.target === config.baseUnit) {
            conversionFactor = conversion.factor;
        } else {
             // If we found a base but it doesn't match config, allow it 
             // IF it is effectively the same (e.g. "Packets" vs "packets")
             if (unitParts.base !== config.baseUnit) {
                 console.warn(`Mismatch: ${unitParts.base} != ${config.baseUnit}`);
             }
        }
    }

    const inputFactor = getPrefixFactor(unitParts.prefix, config.system);
    const targetFactor = getPrefixFactor(config.targetPrefix, config.system);

    return val * inputFactor * conversionFactor / targetFactor;
}