import platform, socket, time, threading
import psutil
from .common import safe
from . import storage, processes as process_monitor, sensors, network
previous=None
lock=threading.Lock()
psutil.cpu_percent()
def snapshot():
    global previous
    with lock:
        cpu=psutil.cpu_percent(); cores=psutil.cpu_percent(percpu=True); ram=psutil.virtual_memory(); swap=psutil.swap_memory(); net=psutil.net_io_counters(); now=time.time(); rates=[0,0] if previous is None else [max(0,(net.bytes_recv-previous[1])/max(.01,now-previous[0])),max(0,(net.bytes_sent-previous[2])/max(.01,now-previous[0]))]; previous=(now,net.bytes_recv,net.bytes_sent)
    freq=safe(psutil.cpu_freq); bat=safe(psutil.sensors_battery)
    disks=storage.collect()
    processes=process_monitor.collect()
    temps,fans=sensors.collect()
    adapters,stats=network.collect()
    return dict(time=now,cpu=cpu,cores=cores,logical=psutil.cpu_count(),physical=psutil.cpu_count(logical=False),frequency=freq.current if freq else None,ram=ram._asdict(),swap=swap._asdict(),uptime=now-psutil.boot_time(),boot=psutil.boot_time(),os=platform.platform(),machine=platform.machine(),processor=platform.processor(),hostname=socket.gethostname(),python=platform.python_version(),disks=disks,processes=processes,temps=temps,fans=fans,adapters=adapters,adapter_stats=stats,network=net._asdict(),download=rates[0],upload=rates[1],battery=bat._asdict() if bat else None,disk_io=safe(lambda:psutil.disk_io_counters()._asdict()),users=[u.name for u in psutil.users()])
