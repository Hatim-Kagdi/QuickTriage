import winreg

def scan_registry():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run")
        index = 0
        entries = []
        while True:
            name, value, _ = winreg.EnumValue(key, index)
            entries.append(f"{name}: {value}")
            index += 1
    except OSError:
        pass
    return "\n".join(entries) if entries else "No autorun registry entries found."