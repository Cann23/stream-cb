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
    "K": 1024,
    "M": 1024 ** 2,
    "G": 1024 ** 3,
    "T": 1024 ** 4,
    "P": 1024 ** 5,
    "E": 1024 ** 6,
    "Z": 1024 ** 7,
    "Y": 1024 ** 8
};

// Default canonical units for each metric type
const defaultUnits = {
    bandwidth: {unit : "GB/s", system : "IEC"},
    FP_rate: {unit : "GF/s", system : "SI"},
    latency: {unit : "ms", system : "SI"},
    runtime: {unit : "s", system : "SI"}
};

// split unit into prefix and base unit
function splitUnit(unit) {
    const match = unit.match(/^([a-zA-Z]?)(.+)$/);
    if (!match) return null;

    return {
        prefix: match[1],
        base: match[2]
    };
}

// Conversion factors to canonical units
const unitConversions = {
    bandwidth: {
        "GB/s": 1,
        "MB/s": 1 / 1024,
        "KB/s": 1 / (1024*1024)
    },
    FP_rate: {
        "GF/s": 1,
        "MF/s": 1 / 1000,
        "KF/s": 1 / 1000000
    },
    latency: {
        "s": 1000, // 1 s = 1000 ms
        "ms": 1,
        "us": 0.001
    },
    runtime: {
        "s": 1,
        "ms": 0.001,
        "min": 60
    }
};

// Function to parse and normalize a value string to canonical unit
function parseAndNormalize(valueStr, metricType) {
    if (!valueStr) return NaN;

    // Trim spaces and match number + unit robustly
    const match = String(valueStr).trim().match(/^([\d.,]+)\s*([a-zA-Z]+\/?[a-zA-Z]*)$/);
    if (!match) return NaN;

    let [_, numStr, unit] = match;
    let num = parseFloat(numStr.replace(/,/g, '')); // remove commas

    const factor = unitConversions[metricType]?.[unit];
    if (factor === undefined) {
        console.warn(`Unknown unit "${unit}" for metric "${metricType}", using as-is`);
        return num;
    }

    return num * factor;
}

