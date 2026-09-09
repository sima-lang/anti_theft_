import time
import psutil
from core.scanner import NetworkScanner
from core.detector import ThreatDetector
from core.firewall import Firewall
from core.encryption import Encryption
from core.logger import Logger
from core.fake_data import FakeData

def main():
    scanner = NetworkScanner()
    detector = ThreatDetector()
    firewall = Firewall()
    encryption = Encryption()
    logger = Logger()
    fake = FakeData()
    
    print("🛡️ Anti-Theft запущен")
    print("🔍 Защита активна...")
    
    while True:
        time.sleep(10)
        
        # 1. Сканируем сеть
        connections = scanner.scan()
        
        # 2. Обнаруживаем угрозы
        threats = detector.detect(connections)
        
        # 3. Блокируем угрозы
        for threat in threats:
            firewall.block(threat)
            logger.log(f"⚠️ Блокировано: {threat['ip']}")
            
            # 4. Отправляем фейки
            fake_data = fake.generate()
            logger.log(f"📤 Отправлены фейковые данные: {fake_data}")
        
        # 5. Шифруем важные файлы (раз в час)
        if int(time.time()) % 3600 < 10:
            encryption.encrypt_file("important_data.txt")
            logger.log("🔒 Файлы зашифрованы")
        
        print(f"🔍 Мониторинг: {len(connections)} подключений")

if __name__ == "__main__":
    main()