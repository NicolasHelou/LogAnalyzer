#from parsers.csv_parser import read_csv
#from operator import itemgetter

def normalize_csv_event(event):
    normal_event = {
        "timestamp": "",
        "severity": "",
        "event_type": "",
        "username": "",
        "source_ip": "",
        "source_format": "",
        "raw_event": None
    }

    raw_event = event

    timestamp = event.get("timestamp")
    severity = event.get("severity")
    eventtype = event.get("event_type")
    user = event.get("username")
    source = event.get("source_ip")    

    if not timestamp:
        timestamp = None
    if not severity:
        severity = None
    if not eventtype:
        eventtype = None
    if not user:
        user = None
    if not source:
        source = None

    normal_event["timestamp"] = timestamp
    normal_event["severity"] = severity
    normal_event["event_type"] = eventtype
    normal_event["username"] = user
    normal_event["source_ip"] = source
    normal_event["source_format"] = "csv"
    normal_event["raw_event"] = raw_event

    return normal_event


def normalize_log_event(event):
    normal_event = {
        "timestamp": "",
        "severity": "",
        "event_type": "",
        "username": "",
        "source_ip": "",
        "source_format": "",
        "raw_event": None
    }

    raw_event = event

    timestamp = event.get("timestamp")
    severity = event.get("severity")
    eventtype = event.get("event_type")
    user = event.get("username")
    source = event.get("source_ip")    

    if not timestamp:
        timestamp = None
    if not severity:
        severity = None
    if not eventtype:
        eventtype = None
    if not user:
        user = None
    if not source:
        source = None

    normal_event["timestamp"] = timestamp
    normal_event["severity"] = severity
    normal_event["event_type"] = eventtype
    normal_event["username"] = user
    normal_event["source_ip"] = source
    normal_event["source_format"] = "log"
    normal_event["raw_event"] = raw_event

    return normal_event


def normalize_txt_event(event):
    normal_event = {
        "timestamp": "",
        "severity": "",
        "event_type": "",
        "username": "",
        "source_ip": "",
        "source_format": "",
        "raw_event": None
    }

    raw_event = event

    timestamp = event.get("timestamp")
    severity = event.get("severity")
    eventtype = event.get("event_type")
    user = event.get("username")
    source = event.get("source_ip")    

    if not timestamp:
        timestamp = None
    if not severity:
        severity = None
    if not eventtype:
        eventtype = None
    if not user:
        user = None
    if not source:
        source = None

    normal_event["timestamp"] = timestamp
    normal_event["severity"] = severity
    normal_event["event_type"] = eventtype
    normal_event["username"] = user
    normal_event["source_ip"] = source
    normal_event["source_format"] = "txt"
    normal_event["raw_event"] = raw_event

    return normal_event