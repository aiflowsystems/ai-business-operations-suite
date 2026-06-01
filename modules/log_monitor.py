def analyze_logs(log_file):
    errors = 0
    warnings = 0
    info = 0

    with open(log_file, "r", encoding="utf-8") as file:
        for line in file:
            line = line.upper()

            if "ERROR" in line:
                errors += 1
            elif "WARNING" in line:
                warnings += 1
            elif "INFO" in line:
                info += 1

    return {
        "errors": errors,
        "warnings": warnings,
        "info": info
    }