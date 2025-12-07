// Default canonical units for each metric type
const defaultUnits = {
    bandwidth: "GB/s",
    FP_rate: "GF/s",
    latency: "ms",
    runtime: "s"
};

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

