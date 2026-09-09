class ThreatDetector:
    def detect(self, connections):
        """Обнаруживает подозрительные IP"""
        threats = []
        for conn in connections:
            ip = conn["ip"]
            # Игнорируем локальные сети
            if not ip.startswith(('127.', '192.168.', '10.', '172.')):
                threats.append(conn)
        return threats