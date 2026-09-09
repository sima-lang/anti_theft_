import os
from cryptography.fernet import Fernet

class Encryption:
    def __init__(self, key_file="secret.key"):
        self.key_file = key_file
        self.key = self._load_key()
        self.cipher = Fernet(self.key)
    
    def _load_key(self):
        """Загружает или создаёт ключ шифрования"""
        if os.path.exists(self.key_file):
            with open(self.key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
            return key
    
    def encrypt_file(self, filepath):
        """Шифрует файл"""
        if not os.path.exists(filepath):
            return
        
        with open(filepath, 'rb') as f:
            data = f.read()
        
        encrypted = self.cipher.encrypt(data)
        
        with open(filepath + '.encrypted', 'wb') as f:
            f.write(encrypted)
        
        os.remove(filepath)
        print(f"🔒 Зашифровано: {filepath}")