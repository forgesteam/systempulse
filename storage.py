import psutil
from .common import safe

def collect():
    disks=[]
    for p in psutil.disk_partitions():
        u=safe(lambda:psutil.disk_usage(p.mountpoint))
        if u: disks.append(dict(drive=p.device,path=p.mountpoint,filesystem=p.fstype,total=u.total,used=u.used,free=u.free,percent=u.percent))
    return disks
