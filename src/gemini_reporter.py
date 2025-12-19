import os
import json
from dotenv import load_dotenv
from google import genai 

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_ai_report(results):
    suspicious_count = len(results.get("suspicious_processes", []))
    clean_count = 20 - suspicious_count
    login_hours = [line.split("at ")[-1].split(":")[0] for line in results.get("login_timeline", "").splitlines() if "at" in line]
    external_conns = sum(1 for line in results.get("network_connections", "").splitlines() if not line.startswith("127.") and not line.startswith("192.168."))
    internal_conns = sum(1 for line in results.get("network_connections", "").splitlines() if line.startswith("127.") or line.startswith("192.168."))

    viz_summary = (
        f"Visualization Summary:\n"
        f"- Process Scan: {suspicious_count} suspicious, {clean_count} clean\n"
        f"- Login Activity: logins at hours {', '.join(login_hours)}\n"
        f"- Network Connections: {external_conns} external, {internal_conns} internal\n"
    )

    prompt = (
        "You are a cybersecurity analyst. Based on the following triage results and visualization summary, "
        "generate a detailed incident report. Include:\n"
        "- Executive summary\n"
        "- Key findings (with severity)\n"
        "- Timeline of events\n"
        "- Risk assessment\n"
        "- Recommendations for remediation\n\n"
        f"{viz_summary}\n\nTriage Results:\n{json.dumps(results, indent=2)}"
    )

    response = client.models.generate_content(
        model="gemini-2.5-pro",
        contents=prompt
    )
    return response.text.strip()