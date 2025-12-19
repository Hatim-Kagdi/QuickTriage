import win32evtlog

def parse_event_logs():
    log_types = ["Security"]
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
    suspicious_events = []

    for log_type in log_types:
        handle = win32evtlog.OpenEventLog(None, log_type)
        events = win32evtlog.ReadEventLog(handle, flags, 0)
        for event in events:
            if event.EventID in [4625, 4672, 20001, 2100]:
                suspicious_events.append(f"Event ID {event.EventID} at {event.TimeGenerated}")
    return "\n".join(suspicious_events) if suspicious_events else "No suspicious event logs found."