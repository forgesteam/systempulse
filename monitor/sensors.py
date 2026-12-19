import psutil
from .common import safe

def collect():
    temps=safe(lambda:{k:[dict(label=x.label,current=x.current,high=x.high,critical=x.critical) for x in v] for k,v in psutil.sensors_temperatures().items()}, {})
    fans=safe(lambda:{k:[dict(label=x.label,rpm=x.current) for x in v] for k,v in psutil.sensors_fans().items()}, {})
    return temps, fans
