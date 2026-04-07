🔐 Encrypted File Transfer & Secure File Storage

📌 Project Overview
This project is a secure client-server based file transfer system developed using Python. It ensures safe communication by encrypting files before transmission and securely storing them on the server.

🚀 Features
- 🔒 AES Encryption for secure file transfer
- 🌐 Client-Server architecture using sockets
- 📁 Upload and download files securely
- 🧩 Chunk-based file transfer (handles large files)
- 🛡️ Data integrity using HMAC (optional)
- 🔄 Resume support (optional enhancement)


🛠️ Technologies Used
- Python
- Socket Programming
- Cryptography (AES Encryption)

▶️ How to Run

1️⃣ Start Server
```bash
python server.py

2️⃣ Run Client
python client.py

3️⃣ Provide File
Place file (example: test.txt)
Enter file path when prompted

📁 Project Structure
project-folder/
│
├── client.py
├── server.py
├── test.txt
├── README.md

🔐 Security Concepts Used
- AES Encryption
- Secure Key Handling
- Data Integrity Check (HMAC)
