import json, os, platform, socket, time, shutil, threading, webbrowser, csv, io
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import psutil
ROOT=Path(__file__).resolve().parent
from monitor.telemetry import snapshot
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            if self.path=='/': data=(ROOT/'dashboard.html').read_bytes(); mime='text/html; charset=utf-8'
            elif self.path in ('/static/style.css','/static/ui.js','/static/pages.js','/static/app.js'):
                data=(ROOT/self.path.lstrip('/')).read_bytes(); mime='text/css' if self.path.endswith('.css') else 'application/javascript'
            elif self.path=='/api/status': data=json.dumps(snapshot()).encode(); mime='application/json'
            else: self.send_error(404); return
            self.send_response(200); self.send_header('Content-Type',mime); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
        except (BrokenPipeError,ConnectionResetError): pass
        except Exception as e: self.send_error(500,str(e))
    def log_message(self,*args): pass
if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8765),Handler); print('SystemPulse: http://127.0.0.1:8765 (Ctrl+C to stop)'); threading.Timer(1,lambda:webbrowser.open('http://127.0.0.1:8765')).start(); server.serve_forever()
