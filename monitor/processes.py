import psutil
from .common import safe

def collect():
    processes=[]
    for p in psutil.process_iter(['pid','name','memory_info','status','num_threads','username']):
        a=p.info; processes.append(dict(pid=a['pid'],name=a['name'],ram=a['memory_info'].rss if a['memory_info'] else 0,status=a['status'],threads=a['num_threads'],user=a['username']))
    processes.sort(key=lambda p:p['ram'],reverse=True)
    return processes
