from datetime import timedelta

SHARE_EXPIRY_MAP = {
    "15m": timedelta(minutes=15),
    "30m": timedelta(minutes=30),
    "1hr": timedelta(hours=1),
    "4hr": timedelta(hours=4),
    "12hr": timedelta(hours=12),
    "1d": timedelta(days=1),
    "2d": timedelta(days=2),
    "7d": timedelta(days=7),
    "never": None,
}
