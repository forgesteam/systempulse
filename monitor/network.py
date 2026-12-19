import psutil
from .common import safe

def collect():
    adapters={k:[dict(address=x.address,family=str(x.family)) for x in v] for k,v in psutil.net_if_addrs().items()}; stats={k:dict(up=v.isup,speed=v.speed,mtu=v.mtu) for k,v in psutil.net_if_stats().items()}
    return adapters, stats
