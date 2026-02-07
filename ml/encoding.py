# Example pretrained mappings (normally learned offline)
PROTO_MAP = {
    "tcp": 0,
    "udp": 1,
    "arp": 2,
    "UNK": 3
}

SERVICE_MAP = {
    "-": 0,
    "http": 1,
    "dns": 2,
    "UNK": 3
}

STATE_MAP = {
    "INT": 0,
    "FIN": 1,
    "UNK": 2
}

# Example scaler stats (normally learned offline)
NUMERIC_MEAN = {
    "dur": 0.5,
    "sbytes": 5000,
    "dbytes": 2000
}

NUMERIC_STD = {
    "dur": 1.0,
    "sbytes": 3000,
    "dbytes": 1500
}


def scale(value, mean, std):
    if std == 0:
        return 0.0
    return (value - mean) / std


def encode_features(cleaned: dict) -> list:
    """
    Takes cleaned feature dict
    Returns numeric vector (list[float])
    """

    # Scale numeric features
    dur = scale(cleaned["dur"], NUMERIC_MEAN["dur"], NUMERIC_STD["dur"])
    sbytes = scale(cleaned["sbytes"], NUMERIC_MEAN["sbytes"], NUMERIC_STD["sbytes"])
    dbytes = scale(cleaned["dbytes"], NUMERIC_MEAN["dbytes"], NUMERIC_STD["dbytes"])

    # Encode categoricals
    proto = PROTO_MAP.get(cleaned["proto"], PROTO_MAP["UNK"])
    service = SERVICE_MAP.get(cleaned["service"], SERVICE_MAP["UNK"])
    state = STATE_MAP.get(cleaned["state"], STATE_MAP["UNK"])

    return [
        dur,
        sbytes,
        dbytes,
        proto,
        service,
        state
    ]