from datetime import datetime

def write_report(file_path, results):
    try:
        with open(file_path, "w") as f:
            f.write("QuickTriage Report\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            f.write("=== System Information ===\n")
            f.write(results.get("system_info", "No system info collected.") + "\n\n")

            f.write("=== Suspicious Processes ===\n")
            suspicious = results.get("suspicious_processes", [])
            if suspicious:
                for proc in suspicious:
                    f.write(f"- {proc['name']} (PID: {proc['pid']})\n")
                    f.write(f"  Path: {proc['path']}\n")
                    f.write(f"  Hash: {proc['hash']}\n\n")
            else:
                f.write("No suspicious processes found.\n")
            
            f.write("=== Login Timeline ===\n")
            timeline = results.get("login_timeline", "No login timeline collected.")
            f.write(timeline + "\n\n")

            f.write("=== Network Connections ===\n")
            net_data = results.get("network_connections", "No network connection data collected.")
            f.write(net_data + "\n\n")

            f.write("=== Attack Summary ===\n")
            summary = results.get("attack_summary", "No attack analysis available.")
            f.write(summary + "\n\n")

            f.write("=== File System Anomalies ===\n")
            f.write(results.get("file_anomalies", "") + "\n\n")

            f.write("=== Registry Autoruns ===\n")
            f.write(results.get("registry_entries", "") + "\n\n")

            f.write("=== Event Log Findings ===\n")
            f.write(results.get("event_logs", "") + "\n\n")

            f.write("=== IOC Enrichment ===\n")
            f.write(results.get("ioc_enrichment", "") + "\n\n")

            f.write("=== Attack Timeline ===\n")
            f.write(results.get("attack_timeline", "") + "\n\n")

            f.write("=== Risk Assessment ===\n")
            f.write(results.get("risk_score", "") + "\n\n")

            f.write("\n=== End of Report ===\n")

    except Exception as e:
        print(f"Error writing report: {str(e)}")