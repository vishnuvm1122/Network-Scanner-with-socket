# Network Scanner with Socket

## 📌 Overview

Network-Scanner-with-Socket is a Python-based TCP port scanner built using the built-in socket library.  
This project demonstrates basic network enumeration and multi-threaded port scanning techniques.

The tool is designed for educational purposes and authorized lab environments.

---

## 🚀 Features

- TCP Port Scanning
- Multi-threaded scanning for faster performance
- Lightweight (no external dependencies)
- Beginner-friendly cybersecurity project
- Easy configuration of target and port range

---

## 🛠 Technologies Used

- Python 3
- Socket Programming
- Threading
- Queue

---

## 📂 Project Structure



Network-Scanner-with-Socket/
│
├── scanner.py
├── README.md
└── requirements.txt


git clone https://github.com/vishnuvm1122/Network-Scanner-with-socket

cd Network-Scanner-with-Socket


### 2️⃣ (Optional) Create Virtual Environment



python3 -m venv venv
source venv/bin/activate


No external libraries are required.

---

## ▶️ How to Run

1. Open `scanner.py`
2. Modify the target IP and port range:



TARGET = "127.0.0.1"
START_PORT = 1
END_PORT = 1024


3. Run the script:



python3 scanner.py


---

## 🖥 Example Output



[+] Scanning Target: 127.0.0.1
[+] Port 22 is OPEN
[+] Port 80 is OPEN

[+] Scan Completed!
[+] Open Ports: [22, 80]


---

## 📋 Requirements

- Python 3.x
- No external dependencies

---

## ⚠️ Disclaimer

This tool is developed for educational purposes and authorized security testing only.  
Do not use this scanner on networks or systems without proper permission.

---

## 📜 License

This project is open-source and available under the MIT License.
