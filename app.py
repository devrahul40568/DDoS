import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import http.server
import socketserver
import time
from collections import defaultdict, deque

# Globals
server_running = False
attack_running = False
request_log = deque(maxlen=1000)
ip_request_times = defaultdict(deque)
DETECTION_THRESHOLD = 100  # total requests in 10 seconds

class SimpleHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        global request_log, ip_request_times
        client_ip = self.client_address[0]
        now = time.time()
        
        # Log request
        request_log.append((client_ip, now))
        ip_request_times[client_ip].append(now)
        
        # Clean old requests (older than 10 seconds)
        for ip in list(ip_request_times.keys()):
            while ip_request_times[ip] and now - ip_request_times[ip][0] > 10:
                ip_request_times[ip].popleft()
            if not ip_request_times[ip]:
                del ip_request_times[ip]
        
        # Respond
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"<html><body><h1>Server Response</h1></body></html>")

class ServerThread(threading.Thread):
    def __init__(self, port=8080):
        super().__init__()
        self.port = port
        self.httpd = None

    def run(self):
        global server_running
        handler = SimpleHTTPRequestHandler
        with socketserver.TCPServer(("", self.port), handler) as httpd:
            self.httpd = httpd
            server_running = True
            print(f"Server started on port {self.port}")
            httpd.serve_forever()

    def stop(self):
        global server_running
        if self.httpd:
            self.httpd.shutdown()
            server_running = False
            print("Server stopped")

class AttackerThread(threading.Thread):
    def __init__(self, target_ip='127.0.0.1', target_port=8080, requests=100):
        super().__init__()
        self.target_ip = target_ip
        self.target_port = target_port
        self.requests = requests

    def run(self):
        import socket
        global attack_running
        for _ in range(self.requests):
            if not attack_running:
                break
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.connect((self.target_ip, self.target_port))
                s.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")
                s.close()
                time.sleep(0.01)  # small delay
            except Exception as e:
                print(f"Attack error: {e}")

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("DDoS Simulator & Detection")
        
        # Server controls
        self.server_thread = None
        self.attack_threads = []
        
        tk.Button(root, text="Start Server", command=self.start_server).pack()
        tk.Button(root, text="Stop Server", command=self.stop_server).pack()
        
        # Attack controls
        tk.Label(root, text="Number of Attack Threads:").pack()
        self.attack_thread_count = tk.IntVar(value=5)
        tk.Entry(root, textvariable=self.attack_thread_count).pack()
        
        tk.Label(root, text="Requests per Thread:").pack()
        self.requests_per_thread = tk.IntVar(value=50)
        tk.Entry(root, textvariable=self.requests_per_thread).pack()
        
        tk.Button(root, text="Start Attack", command=self.start_attack).pack()
        tk.Button(root, text="Stop Attack", command=self.stop_attack).pack()
        
        # Logs
        tk.Label(root, text="Logs & Alerts:").pack()
        self.log_area = scrolledtext.ScrolledText(root, width=60, height=20)
        self.log_area.pack()
        
        # Periodic check for detection
        self.root.after(2000, self.check_detection)
    
    def log(self, message):
        self.log_area.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {message}\n")
        self.log_area.see(tk.END)
    
    def start_server(self):
        global server_running
        if server_running:
            messagebox.showinfo("Info", "Server already running")
            return
        self.server_thread = ServerThread()
        self.server_thread.daemon = True
        self.server_thread.start()
        self.log("Server started")
    
    def stop_server(self):
        global server_running
        if self.server_thread and server_running:
            self.server_thread.stop()
            self.log("Server stopped")
        else:
            self.log("Server not running")
    
    def start_attack(self):
        global attack_running
        if not server_running:
            messagebox.showerror("Error", "Start server first!")
            return
        attack_running = True
        self.attack_threads = []
        count = self.attack_thread_count.get()
        reqs = self.requests_per_thread.get()
        for _ in range(count):
            t = AttackerThread(requests=reqs)
            t.daemon = True
            t.start()
            self.attack_threads.append(t)
        self.log(f"Attack started with {count} threads, {reqs} requests each")
    
    def stop_attack(self):
        global attack_running
        attack_running = False
        self.log("Attack stopped")
    
    def check_detection(self):
        # Simple detection: count total requests in last 10 seconds
        now = time.time()
        recent_requests = [t for ip, t in request_log if now - t < 10]
        if len(recent_requests) > DETECTION_THRESHOLD:
            self.log(f"*** ALERT: High traffic detected! {len(recent_requests)} requests in last 10 seconds ***")
        self.root.after(2000, self.check_detection)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
