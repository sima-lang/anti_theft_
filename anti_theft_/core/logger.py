import os
from datetime import datetime

class Logger:
    def __init__(self, log_file="security.log"):
        self.log_file = log_file
    
    def log(self, message):
        """Записывает лог"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"{timestamp} | {message}\n")
        print(f"📝 {message}")