[README.md](https://github.com/user-attachments/files/35689786/README.3.md)
![License](https://img.shields.io/badge/License-MIT-green)
# 🛡️ Anti-Theft

> Защита данных от кражи — обнаруживает, блокирует и обманывает злоумышленников

---

## 🚀 О проекте

**Anti-Theft** — это программа для защиты ПК от удалённого доступа. Она работает в фоне, сканирует сеть и автоматически:

- 🔍 **Обнаруживает** подозрительные подключения
- 🛡️ **Блокирует** опасные IP через Windows Firewall
- 🎭 **Отправляет фейковые данные** злоумышленнику
- 🔒 **Шифрует** важные файлы
- 📝 **Всё логирует** в `security.log`

---

## 🛠️ Технологии

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![License](https://img.shields.io/badge/License-MIT-green)

- **Python 3.12+** — основа проекта
- **Psutil** — мониторинг сетевых подключений
- **Cryptography** — шифрование данных
- **Windows Firewall** — блокировка подозрительных IP

---

## 📦 Установка

```bash
# Клонируем репозиторий
git clone https://github.com/sima-lang/anti_theft_.git
cd anti_theft_

# Устанавливаем зависимости
pip install -r requirements.txt

# Запускаем
python main.py


⚠️ Внимание: Программа предназначена для образовательных целей. Используйте на свой страх и риск.
