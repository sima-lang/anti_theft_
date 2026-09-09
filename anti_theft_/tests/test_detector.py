import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.detector import ThreatDetector

def test_detector():
    detector = ThreatDetector()
    test_connections = [
        {"ip": "8.8.8.8", "port": 80},
        {"ip": "192.168.1.1", "port": 443}
    ]
    threats = detector.detect(test_connections)
    assert len(threats) == 1
    assert threats[0]["ip"] == "8.8.8.8"
    print("✅ Тест детектора пройден")

if __name__ == "__main__":
    test_detector()