def clean_event(raw_event: dict) -> dict:
    """
    Takes a raw Kafka event (dict of strings)
    Returns a cleaned, ML-safe feature dict
    """

    cleaned = {}

    # 1. Fix UTF-8 BOM issue (ï»¿id -> id)
    if "ï»¿id" in raw_event:
        raw_event["id"] = raw_event.pop("ï»¿id")

    # 2. Explicitly drop forbidden fields (NO LEAKAGE)
    forbidden_fields = {"label", "attack_cat"}
    for field in forbidden_fields:
        raw_event.pop(field, None)

    # 3. Safe numeric parsing
    def to_float(value, default=0.0):
        try:
            return float(value)
        except (TypeError, ValueError):
            return default

    def to_int(value, default=0):
        try:
            return int(float(value))
        except (TypeError, ValueError):
            return default

    # 4. Build feature vector (ONLY trusted fields)
    cleaned["dur"] = to_float(raw_event.get("dur"))
    cleaned["sbytes"] = to_int(raw_event.get("sbytes"))
    cleaned["dbytes"] = to_int(raw_event.get("dbytes"))

    cleaned["proto"] = raw_event.get("proto", "UNK")
    cleaned["service"] = raw_event.get("service", "UNK")
    cleaned["state"] = raw_event.get("state", "UNK")

    return cleaned