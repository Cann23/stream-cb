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

// Define known base units to help the parser distinguish prefix from unit
const KNOWN_BASE_UNITS = ["B/s", "F/s", "s", "B", "Hz", "min", "h", "d"];

// Generic map for converting different bases (e.g. min -> s)
const BASE_CONVERSIONS = {
    "min": { target: "s", factor: 60 },
    "h":   { target: "s", factor: 3600 },
    "d":   { target: "s", factor: 86400 }
};

function splitUnit(fullUnitString) {
    // exact match
    if (KNOWN_BASE_UNITS.includes(fullUnitString)) {
        return { prefix: "", base: fullUnitString };
    }

    // suffix match
    for (const base of KNOWN_BASE_UNITS) {
        if (fullUnitString.endsWith(base)) {
            const prefix = fullUnitString.slice(0, -base.length);
            return { prefix: prefix, base: base };
        }
    }

    return null;
}

// Conversion factors to canonical units
const metricConfig = {
    bandwidth: {
        baseUnit: "B/s",
        targetPrefix: "G",   // Output will be in GB/s
        system: "IEC"        // Use 1024 math
    },
    FP_rate: {
        baseUnit: "F/s",
        targetPrefix: "G",   // Output will be in GF/s
        system: "SI"         // Use 1000 math
    },
    latency: {
        baseUnit: "s",
        targetPrefix: "m",   // Output will be in ms
        system: "SI"
    },
    runtime: {
        baseUnit: "s",
        targetPrefix: "",    // Output will be in s (no prefix)
        system: "SI"
    }
};

/**
 * Registers a new metric or updates an existing one.
 * @param {string} name - The metric key (e.g., "Power", "Energy")
 * @param {string} baseUnit - The base physical unit (e.g., "W", "J")
 * @param {string} targetPrefix - The desired output prefix (e.g., "k", "m", "")
 * @param {string} system - "SI" (1000) or "IEC" (1024)
 */
function registerMetric(name, baseUnit, targetPrefix = "", system = "SI") {
    // Basic validation
    if (!baseUnit) {
        console.error(`Cannot register metric "${name}": missing baseUnit.`);
        return;
    }
    
    // Add to our known bases if not already there, 
    if (!KNOWN_BASE_UNITS.includes(baseUnit)) {
        KNOWN_BASE_UNITS.push(baseUnit);
    }

    // Save configuration
    metricConfig[name] = {
        baseUnit: baseUnit,
        targetPrefix: targetPrefix,
        system: system
    };
    
    console.log(`Metric registered: ${name} -> Output in ${targetPrefix}${baseUnit} (${system})`);
}

// Function to parse and normalize a value string to canonical unit
function parseAndNormalize(valueStr, metricType) {
    if (!valueStr) return NaN;

    const match = String(valueStr).trim().match(/^([\d.,]+)\s*(\S+)$/);
    if (!match) return NaN;

    let [_, numStr, unitStr] = match;
    let val = parseFloat(numStr.replace(/,/g, '')); // Handle "1,024"

    const config = metricConfig[metricType];
    if (!config) {
        console.warn(`Unknown metric type: "${metricType}". Returning raw value.`);
        return val;
    }

    const unitParts = splitUnit(unitStr);
    if (!unitParts) {
        console.warn(`Unknown unit format: "${unitStr}".`);
        return val;
    }

    // Handle base unit conversion if necessary
    let conversionFactor = 1;

    if (unitParts.base !== config.baseUnit) {
        // Check if we have a defined conversion rule (e.g., min -> s)
        const conversion = BASE_CONVERSIONS[unitParts.base];
        
        if (conversion && conversion.target === config.baseUnit) {
            conversionFactor = conversion.factor;
            // We have successfully bridged the gap, proceed as normal
        } else {
            console.warn(`Unit Mismatch! Expected "${config.baseUnit}" or compatible, got "${unitParts.base}".`);
            return val;
        }
    }

    const inputFactor = getPrefixFactor(unitParts.prefix, config.system);
    const targetFactor = getPrefixFactor(config.targetPrefix, config.system);

    // Formula: Val * Prefix * BaseConversion / TargetPrefix
    return val * inputFactor * conversionFactor / targetFactor;
}