import subprocess
import os

class Firewall:
    def block(self, threat):
        """Блокирует IP через Windows Firewall"""
        ip = threat["ip"]
        if os.name == 'nt':
            subprocess.run([
                "netsh", "advfirewall", "firewall", "add", "rule",
                f"name=Block_{ip}", "dir=in", "action=block", f"remoteip={ip}"
            ], capture_output=True)
        print(f"🛡️ Блокировано: {ip}")