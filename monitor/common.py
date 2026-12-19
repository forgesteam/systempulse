def safe(fn, default=None):
    try: return fn()
    except Exception: return default
