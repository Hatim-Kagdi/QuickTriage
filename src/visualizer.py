from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

def get_dashboard_canvas(results):
    fig = Figure(figsize=(12, 4))
    canvas = FigureCanvas(fig)
    ax1 = fig.add_subplot(131)
    ax2 = fig.add_subplot(132)
    ax3 = fig.add_subplot(133)

    # Process chart
    suspicious = len(results.get("suspicious_processes", []))
    clean = 20 - suspicious
    ax1.pie([suspicious, clean], labels=["Suspicious", "Clean"], autopct="%1.0f%%", colors=["red", "green"])
    ax1.set_title("Process Scan")

    # Login chart
    login_data = results.get("login_timeline", "")
    hours = {}
    for line in login_data.splitlines():
        if "at" in line:
            hour = line.split("at ")[-1].split(":")[0]
            hours[hour] = hours.get(hour, 0) + 1
    ax2.bar(hours.keys(), hours.values(), color="blue")
    ax2.set_title("Login Activity")

    # Network chart
    net_data = results.get("network_connections", "")
    external = sum(1 for line in net_data.splitlines() if not line.startswith("127.") and not line.startswith("192.168."))
    internal = sum(1 for line in net_data.splitlines() if line.startswith("127.") or line.startswith("192.168."))
    ax3.barh(["External", "Internal"], [external, internal], color=["orange", "gray"])
    ax3.set_title("Network Connections")

    return canvas