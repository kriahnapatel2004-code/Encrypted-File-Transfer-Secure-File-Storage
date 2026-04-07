import socket
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes

KEY = b'1234567890123456'

def encrypt_data(data):
    iv = get_random_bytes(16)
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    return iv + cipher.encrypt(pad(data, AES.block_size))

client = socket.socket()
client.connect(("127.0.0.1", 5000))

file_path = input("Enter file path: ")

with open(file_path, "rb") as f:
    file_data = f.read()

encrypted = encrypt_data(file_data)

client.send(encrypted)

print("File sent securely!")

client.close()