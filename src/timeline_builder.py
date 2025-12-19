def build_timeline(results):
    timeline = []
    for proc in results.get("suspicious_processes", []):
        timeline.append(f"{proc['name']} executed from {proc['path']}")
    for line in results.get("login_timeline", "").splitlines():
        if "logged in at" in line:
            timeline.append(line)
    for line in results.get("network_connections", "").splitlines():
        if "→" in line:
            timeline.append(f"Connection: {line}")
    return "\n".join(timeline) if timeline else "No timeline events found."