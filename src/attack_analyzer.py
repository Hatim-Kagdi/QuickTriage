from datetime import datetime

def analyze(results):
    summary = []
    suspicious = results.get("suspicious_processes", [])
    logins = results.get("login_timeline", "")
    network = results.get("network_connections", "")

    # Suspicious processes
    if suspicious:
        summary.append("🧪 Suspicious processes detected:")
        for proc in suspicious:
            if "Downloads" in proc["path"] or "Temp" in proc["path"]:
                summary.append(f"- {proc['name']} ran from a risky location ({proc['path']}) at unknown time.")
            else:
                summary.append(f"- {proc['name']} matched a known malware hash ({proc['hash']}).")
    else:
        summary.append("✅ No known malware processes detected.")

    # Odd login times
    if logins:
        lines = logins.splitlines()
        for line in lines:
            if "logged in at" in line:
                time_str = line.split("at ")[-1]
                try:
                    login_time = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
                    if login_time.hour < 5 or login_time.hour > 22:
                        summary.append(f"⚠️ Suspicious login: {line} (odd hour)")
                except:
                    continue
    else:
        summary.append("⚠️ No login data available.")

    # Suspicious network connections
    if network and "→" in network:
        lines = network.splitlines()
        for conn in lines:
            if conn.startswith("127.") or conn.startswith("192.168."):
                continue  # Skip local connections
            summary.append(f"🌐 External connection detected: {conn}")
    else:
        summary.append("✅ No external network connections found.")

    return "\n".join(summary)