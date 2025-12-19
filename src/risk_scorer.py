def calculate_risk(results):
    score = 0
    if results.get("suspicious_processes"):
        score += 40
    if "Downloads" in str(results.get("suspicious_processes", "")):
        score += 10
    if "External connection" in results.get("network_connections", ""):
        score += 20
    if "odd hour" in results.get("login_timeline", ""):
        score += 10
    if "Event ID 4625" in results.get("event_logs", ""):
        score += 20

    level = "Safe"
    if score >= 70:
        level = "Compromised"
    elif score >= 40:
        level = "Suspicious"

    return f"Risk Score: {score}/100\nStatus: {level}"