import psutil
import hashlib
import os

def hash_file(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
            return hashlib.md5(data).hexdigest()
    except Exception:
        return None  # File might be locked or inaccessible

def scan_processes(ioc_hashes):
    suspicious = []
    for proc in psutil.process_iter(['pid', 'name', 'exe']):
        try:
            exe_path = proc.info['exe']
            if exe_path and os.path.exists(exe_path):
                file_hash = hash_file(exe_path)
                if file_hash and file_hash in ioc_hashes:
                    suspicious.append({
                        "pid": proc.info['pid'],
                        "name": proc.info['name'],
                        "path": exe_path,
                        "hash": file_hash
                    })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return suspicious