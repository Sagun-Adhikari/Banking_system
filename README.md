# 🏦 Django Banking System (Mini Fintech Project)

A fully functional **banking web application** built using Django.  
This project simulates basic banking operations such as user accounts, balance management, and real-time money transfers between users.

---

## 📌 Project Overview

This project is designed as a **learning-based fintech system** to understand how real banking logic works in backend development using Django.

It includes:
- User authentication system
- Account balance management
- Secure money transfer between users
- Transaction history tracking

---

## 🚀 Features

### 🔐 Authentication System
- User Signup (Register new account)
- User Login / Logout
- Secure session-based authentication using Django

---

### 💰 Bank Account System
- Each user automatically gets a bank account on signup
- View current balance on dashboard
- Balance updates in real-time after transactions

---

### 💸 Money Transfer System
- Transfer money between registered users
- Prevents insufficient balance transfer
- Updates sender and receiver balances instantly
- Handles invalid usernames safely

---

### 📜 Transaction History
- Stores all transactions in database
- Shows:
  - Sender
  - Receiver
  - Amount
  - Timestamp
- Displays personal transaction history for each user

---

## 🧠 How It Works

1. User signs up → account is automatically created
2. User logs in → redirected to dashboard
3. Dashboard shows current balance
4. User enters receiver username + amount
5. System validates:
   - user exists
   - sufficient balance
6. Money is transferred instantly
7. Transaction is saved in database
8. Both accounts are updated

---

## 🛠️ Tech Stack

| Technology | Usage |
|------------|------|
| Python | Backend logic |
| Django | Web framework |
| SQLite | Database |
| HTML | Frontend structure |
| CSS | Styling & animations |

---

## 📂 Project Structure
Banking_system/
│
├── home/
│ ├── models.py # Account & Transaction models
│ ├── views.py # Banking logic (transfer, login, etc.)
│ ├── urls.py
│ └── templates/
│ ├── login.html
│ ├── signin.html
│ ├── index.html
│ ├── transfer.html
│ └── transactions.html
│
├── bank/
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── db.sqlite3
├── manage.py
└── README.md


---

## ⚙️ Installation & Setup

### 1. Clone repository
```bash
git clone https://github.com/your-username/Banking_system.git
cd Banking_system
2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install dependencies
pip install django
4. Run migrations
python manage.py makemigrations
python manage.py migrate
5. Create superuser (optional)
python manage.py createsuperuser
6. Run server
python manage.py runserver

Open in browser:

http://127.0.0.1:8000/
🔐 Security Notes

⚠️ This is a learning project, not production-ready banking software.

Limitations:

No encryption for transactions
No payment gateway integration
No fraud detection system
Uses SQLite (not scalable for real banking)
📈 Future Improvements
REST API (Django REST Framework)
AJAX real-time transfers
WebSocket live balance updates
Payment gateway integration
Admin analytics dashboard
Mobile responsive UI upgrade
Transaction rollback system
🎨 UI Improvements (Optional Upgrade)

Current UI includes:

Simple animated login/signup pages
Basic dashboard layout
Clean transaction table

Future UI upgrades planned:

Modern fintech UI (like Paytm / Google Pay)
Dark mode
Charts for transaction history
Responsive mobile design
👨‍💻 Author

Developed by: Sagun Adhikari
Project Type: Django Learning / Portfolio Project

⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it
💡 Improve it further
📌 License

This project is for educational purposes only.


---

If you want next upgrade, I can also:
- :contentReference[oaicite:0]{index=0}
- or :contentReference[oaicite:1]{index=1}

Just tell me 👍
