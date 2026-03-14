# Django Task Management Dashboard

A role-based **Task Management System built with Django** that allows administrators to manage tasks while managers and users can view them through dedicated dashboards.

This project demonstrates **Django CRUD operations, role-based panels, Bootstrap UI, and JavaScript-powered search functionality**.

---

## 🚀 Features

* **Admin Dashboard**

  * Add tasks
  * Edit tasks
  * Delete tasks
  * View all tasks

* **Manager Dashboard**

  * View tasks assigned by admin
  * Search tasks by heading or description

* **User Dashboard**

  * View tasks
  * Search tasks using dynamic search popup

* **Search Functionality**

  * Global search bar in navbar
  * JavaScript powered live search
  * Popup results without modifying the task list

* **Responsive UI**

  * Built using **Bootstrap 5**
  * Clean and modern task layout

---

## 🛠️ Tech Stack

* **Backend**

  * Python
  * Django

* **Frontend**

  * HTML
  * Bootstrap
  * JavaScript

* **Database**

  * SQLite3

* **Version Control**

  * Git
  * GitHub

---

## 📂 Project Structure

```
todotask/
│
├── admininfo/        # Admin task management app
├── managerinfo/      # Manager dashboard
├── user/             # User dashboard
│
├── static/
│   └── js/
│       └── main.js   # Search functionality
│
├── templates/
│   ├── base.html
│   ├── admin_info.html
│   ├── manager_info.html
│   ├── user_info.html
│   ├── add_task.html
│   └── update.html
│
├── todotask/         # Main Django project settings
│
├── manage.py
└── db.sqlite3
```

## 📸 Screenshots

You can add screenshots of:

* Admin Dashboard
![alt text](<Screenshot 2026-03-14 105927.png>)
* Manager 
![alt text](<Screenshot 2026-03-14 105853.png>)
* User Dashboard
![alt text](<Screenshot 2026-03-14 105715.png>)
* Search functionality
![alt text](<Screenshot 2026-03-14 110343.png>)

Example:

```
screenshots/admin_dashboard.png

```

---

## 📌 Future Improvements

* User authentication and login system
* Task priority levels
* Due date and task status tracking
* Role-based permission control
* AJAX live search
* Notifications for new tasks

---

## 👨‍💻 Author

**Karthik M**

Python Developer | Django Developer

---

## ⭐ Contributing

Contributions, suggestions, and improvements are welcome.

---

## 📄 License

This project is open-source and available under the **MIT License**.
