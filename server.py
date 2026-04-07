import socket
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import os

KEY = b'1234567890123456'  # 16 byte key

def decrypt_data(data):
    iv = data[:16]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(data[16:]), AES.block_size)

server = socket.socket()
server.bind(("0.0.0.0", 5000))
server.listen(1)

print("Server listening on port 5000...")

conn, addr = server.accept()
print("Connected from:", addr)

data = conn.recv(1000000)

filename = "received_files/received_file.txt"

os.makedirs("received_files", exist_ok=True)

decrypted = decrypt_data(data)

with open(filename, "wb") as f:
    f.write(decrypted)

print("File received and decrypted!")

conn.close()