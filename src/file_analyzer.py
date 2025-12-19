import os
import time

def scan_file_system():
    suspicious_files = []
    paths = [os.environ.get("TEMP"), os.path.expanduser("~/Downloads"), os.environ.get("APPDATA")]
    now = time.time()

    for path in paths:
        if not path or not os.path.exists(path):
            continue
        for root, _, files in os.walk(path):
            for file in files:
                if file.endswith((".exe", ".dll", ".bat")):
                    full_path = os.path.join(root, file)
                    mtime = os.path.getmtime(full_path)
                    if now - mtime < 3600:  # modified in last hour
                        suspicious_files.append(f"{file} modified recently in {root}")
    return "\n".join(suspicious_files) if suspicious_files else "No suspicious file activity detected."