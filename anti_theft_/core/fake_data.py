import random
import string

class FakeData:
    def __init__(self):
        self.names = ["Иван", "Петр", "Сергей", "Анна", "Елена"]
        self.cities = ["Москва", "СПб", "Новосибирск", "Екатеринбург"]
    
    def generate(self):
        """Генерирует фейковые данные"""
        return {
            "password": self._fake_password(),
            "card": self._fake_card(),
            "name": random.choice(self.names),
            "city": random.choice(self.cities),
            "ip": f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
        }
    
    def _fake_password(self, length=12):
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))
    
    def _fake_card(self):
        return f"{random.randint(1000,9999)}-{random.randint(1000,9999)}-{random.randint(1000,9999)}-{random.randint(1000,9999)}"