import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.scanner import NetworkScanner

def test_scanner():
    scanner = NetworkScanner()
    result = scanner.scan()
    assert isinstance(result, list)
    print("✅ Тест сканера пройден")

if __name__ == "__main__":
    test_scanner()