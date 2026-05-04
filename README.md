# 🏫 Hall Booking System

A Flask-based web application for managing hall bookings in colleges. Users (Presidents) can book and unbook halls, while admins can manage hall data.

---

## 🚀 Features

* User login system (President role)
* Book and unbook halls
* View hall capacity and details
* Booking linked to specific users
* MySQL database integration
* Demo data support for quick setup

---

## 🛠️ Tech Stack

* Flask (Python)
* MySQL
* HTML, CSS
* Jinja2 Templates
* Flask Sessions

---

## 📁 Project Structure

```
hall-booking-system/
│
├── app.py
├── database.sql
├── requirements.txt
├── .gitignore
├── .env.example
│
├── templates/
├── static/
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/hall-booking-system.git
cd hall-booking-system
```

---

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup MySQL database

Run the SQL file:

```bash
mysql -u root -p < database.sql
```

OR inside MySQL:

```sql
source database.sql;
```

This will create:

* Database
* Tables
* Optional demo data

---

### 5. Configure environment variables

Copy `.env.example` → rename to `.env`

Fill in your details:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=hall_booking
SECRET_KEY=your_secret_key
```

---

### 6. Run the application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🎯 Demo Data

The `database.sql` file includes optional demo data:

* Sample halls
* Sample users (presidents)
* Optional booking entries

---

## 🧠 How It Works

* Presidents log in and book halls
* Each booking is linked using `hall_id` and `user_id`
* Booked halls show **Unbook** option
* Status field controls active/cancelled bookings

---

---

## 🚀 Future Improvements

* Admin dashboard for hall management
* Time-slot based booking system
* Email notifications
* Real-time booking updates
