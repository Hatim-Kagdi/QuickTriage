import platform
import socket
import psutil
from datetime import datetime, timedelta

def get_system_info():
    try:
        info = []
        info.append(f"Hostname: {socket.gethostname()}")
        info.append(f"IP Address: {socket.gethostbyname(socket.gethostname())}")
        info.append(f"Operating System: {platform.system()} {platform.release()}")
        info.append(f"Architecture: {platform.machine()}")
        info.append(f"Processor: {platform.processor()}")

        boot_time = datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.now() - boot_time
        info.append(f"System Uptime: {str(timedelta(seconds=int(uptime.total_seconds())))}")

        users = psutil.users()
        if users:
            info.append("Logged-in Users:")
            for user in users:
                info.append(f" - {user.name} (since {datetime.fromtimestamp(user.started).strftime('%Y-%m-%d %H:%M:%S')})")
        else:
            info.append("No active users found.")

        return "\n".join(info)

    except Exception as e:
        return f"Error collecting system info: {str(e)}"