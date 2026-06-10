# ⚡ Online Quiz Application

A full-stack web quiz app built with Python Flask + MySQL.

---

## 📁 Project Structure

```
online_quiz_app/
├── app.py                 ← Flask backend (all routes)
├── requirements.txt       ← Python packages
├── setup_database.sql     ← Run this in MySQL first
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── home.html
    ├── login.html
    ├── register.html
    ├── quiz.html
    ├── result.html
    ├── admin.html
    └── edit_question.html
```

---

## ⚙️ Setup Steps (VS Code)

### Step 1 — Install Python packages
Open the VS Code terminal (`Ctrl + ~`) and run:
```bash
pip install flask mysql-connector-python
```

### Step 2 — Set up MySQL database
Open MySQL Workbench (or terminal) and run:
```bash
mysql -u root -p < setup_database.sql
```
Or open `setup_database.sql` in MySQL Workbench and click **Execute**.

### Step 3 — Configure your DB password
Open `app.py` and update line 13:
```python
'password': '',   # ← Put your MySQL root password here
```

### Step 4 — Run the app
In VS Code terminal:
```bash
python app.py
```
Then open your browser at: **http://127.0.0.1:5000**

---

## 🔑 Default Admin Login
| Email           | Password   |
|-----------------|------------|
| admin@quiz.com  | admin123   |

---

## 🗂️ Pages & Routes

| Route           | Description                    |
|-----------------|-------------------------------|
| `/`             | Home page                      |
| `/register`     | User registration              |
| `/login`        | User login                     |
| `/quiz`         | Take the quiz (login required) |
| `/result`       | View your score                |
| `/admin`        | Admin panel (admin only)       |
| `/admin/add`    | Add question (POST)            |
| `/admin/edit/<id>` | Edit a question             |
| `/admin/delete/<id>` | Delete a question         |

---

## 🔌 API Endpoints

| Endpoint         | Method | Description                    |
|------------------|--------|-------------------------------|
| `/api/questions` | GET    | Returns all questions as JSON |
| `/api/submit`    | POST   | Submits answers, returns score |

---

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, JavaScript (Vanilla)
- **Backend:** Python 3, Flask
- **Database:** MySQL (via mysql-connector-python)
