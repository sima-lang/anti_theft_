import psutil

class NetworkScanner:
    def scan(self):
        """Сканирует сеть"""
        connections = []
        for conn in psutil.net_connections():
            if conn.status == 'ESTABLISHED' and conn.raddr:
                connections.append({
                    "ip": conn.raddr[0],
                    "port": conn.raddr[1],
                    "local_ip": conn.laddr[0],
                    "local_port": conn.laddr[1]
                })
        return connections