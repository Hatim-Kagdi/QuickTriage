import psutil

def get_network_connections():
    try:
        connections = []
        for conn in psutil.net_connections(kind='inet'):
            if conn.status == 'ESTABLISHED' and conn.raddr:
                connections.append(f"{conn.laddr.ip}:{conn.laddr.port} → {conn.raddr.ip}:{conn.raddr.port}")
        return "\n".join(connections) if connections else "No active network connections found."
    except Exception as e:
        return f"Error retrieving network connections: {str(e)}"