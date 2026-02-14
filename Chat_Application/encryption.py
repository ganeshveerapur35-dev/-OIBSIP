from cryptography.fernet import Fernet

# 🔐 Your Fixed Secret Key (DO NOT CHANGE)
KEY = b'LvfPi8OLIEqYI9hrS2mw11oK8Kei4-ud0WLN3L-B07U='

cipher = Fernet(KEY)

def encrypt_message(message):
    return cipher.encrypt(message.encode())

def decrypt_message(encrypted_message):
    return cipher.decrypt(encrypted_message).decode()
