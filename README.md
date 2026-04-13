# 📞 Contact Book (Python + PostgreSQL)

A command-line based Contact Management System built using **Python** and **PostgreSQL**.
This application allows users to efficiently manage contacts with features like adding, viewing, updating, and deleting records.

---

## 🚀 Features

* ➕ Add new contacts
* 📋 View all saved contacts
* ✏️ Edit existing contact details
* ❌ Delete contacts
* 🔢 Auto-generated unique ID for each contact
* 🗄️ Persistent data storage using PostgreSQL

---

## 🛠️ Tech Stack

* **Python**
* **PostgreSQL**
* **psycopg2**

---

## 📂 Project Structure

```id="cb_structure"
contact-book-python/
│
├── contactbook.py     # Main application file
├── README.md          # Documentation
└── .gitignore
```

---

## ▶️ How to Run the Project

### 1. Clone the repository

```id="cb_clone"
git clone https://github.com/YOUR_USERNAME/contact-book-python.git
```

### 2. Navigate to the project directory

```id="cb_cd"
cd contact-book-python
```

### 3. Install dependencies

```id="cb_install"
pip install psycopg2
```

### 4. Set up PostgreSQL

* Create a database named `contact_book`
* Update your database credentials in `contactbook.py` if needed

### 5. Run the application

```id="cb_run"
python contactbook.py
```

---
## 📸 Sample Output

```text id="random_numbers_output"
------------------------------
        CONTACT BOOK
------------------------------

ID            : 1
NAME          : Preethi
COUNTRY       : India
COUNTRY CODE  : +91
PHONE         : 9876543210

------------------------------

ID            : 2
NAME          : Firoz
COUNTRY       : India
COUNTRY CODE  : +91
PHONE         : 9123456780
```


## 📌 Future Improvements

* 🔍 Search contacts by name or ID
* 🧾 Better formatted table output
* 🖥️ GUI version (Tkinter or Web app)
* 🔐 Input validation improvements
* 🌐 Deploy as a web-based application

---

## 🎯 Learning Outcomes

This project helped in understanding:

* Database integration with Python
* CRUD operations (Create, Read, Update, Delete)
* Writing SQL queries and executing them in Python
* Debugging real-world issues (database schema, data handling)
* Building menu-driven CLI applications

---

## 👩‍💻 Author

**Harika Preethi**
Aspiring Software Developer | Learning Python, SQL & Cloud

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

