import psutil
from datetime import datetime

def get_login_timeline():
    try:
        timeline = []
        users = psutil.users()
        for user in users:
            login_time = datetime.fromtimestamp(user.started).strftime('%Y-%m-%d %H:%M:%S')
            timeline.append(f"{user.name} logged in at {login_time}")
        return "\n".join(timeline) if timeline else "No login records found."
    except Exception as e:
        return f"Error retrieving login timeline: {str(e)}"