# 📝 Python To-Do List Application

A simple, efficient, and user-friendly **Command-Line To-Do List Application** developed in Python as part of the **Codveda Technology Python Development Internship (Level 2 - Intermediate)**.

The application enables users to manage daily tasks using a menu-driven interface with persistent JSON storage. It demonstrates fundamental Python concepts including file handling, modular programming, exception handling, and data management.

---

## 🚀 Features

- ➕ Add New Tasks
- 📋 View All Tasks
- ✏️ Edit Existing Tasks
- 🗑️ Delete Tasks
- ✅ Mark Tasks as Completed
- 🔍 Search Tasks by Keyword
- 📂 Filter Pending and Completed Tasks
- 📊 View Task Statistics
- 📌 Sort Tasks by Priority
- 💾 Automatic JSON Data Storage
- 📅 Due Date Validation
- ⚠️ Input Validation & Error Handling

---

## 🛠️ Technologies Used

- Python 3
- JSON
- OS Module
- Datetime Module

---

## 📁 Project Structure

```
ToDo-List-Application/
│
├── main.py
├── tasks.json
├── README.md
└── screenshots/
    ├── home-menu.png
    ├── add-task.png
    ├── view-tasks.png
    ├── completed-task.png
    ├── search-task.png
    ├── statistics.png
    ├── priority-sort.png
    └── edit-task.png
```

---

## ▶️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/todo-list-application.git
```

### 2. Navigate to the Project Directory

```bash
cd todo-list-application
```

### 3. Run the Application

```bash
python main.py
```

---

## 📸 Application Screenshots

### 🏠 Home Menu

![Home Menu](screenshots/home-menu.png)

---

### ➕ Add New Task

![Add Task](screenshots/add-task.png)

---

### 📋 View All Tasks

![View Tasks](screenshots/view-tasks.png)

---

### ✅ Completed Task

![Completed Task](screenshots/completed-task.png)

---

### 🔍 Search Task

![Search Task](screenshots/search-task.png)

---

### 📊 Task Statistics

![Statistics](screenshots/statistics.png)

---

### 📌 Sort Tasks by Priority

![Priority Sort](screenshots/priority-sort.png)

---

### ✏️ Edit Task

![Edit Task](screenshots/edit-task.png)

---

## 💾 Data Storage

All task information is stored in **tasks.json**.

Each task contains:

- Task ID
- Task Title
- Priority
- Due Date
- Completion Status
- Created Timestamp
- Completed Timestamp

The application automatically creates the JSON file if it does not exist, ensuring seamless task persistence between sessions.

---

## 📊 Sample Statistics

```
Total Tasks      : 3
Completed Tasks  : 1
Pending Tasks    : 2
Completion Rate  : 33.3%

Priority Distribution

High   : 1
Medium : 1
Low    : 1
```

---

## ⚠️ Error Handling

The application gracefully handles various scenarios, including:

- Invalid menu selections
- Empty task titles
- Invalid task IDs
- Invalid due date format
- Corrupted JSON files
- Missing `tasks.json` file

---

## 📚 Python Concepts Demonstrated

This project demonstrates practical implementation of:

- Functions
- Modular Programming
- Lists & Dictionaries
- JSON File Handling
- Exception Handling
- Conditional Statements
- Loops
- Date & Time Handling
- User Input Validation

---

## 🔮 Future Improvements

Potential future enhancements include:

- Task Categories
- Reminder Notifications
- Export Tasks to CSV
- Graphical User Interface (Tkinter)
- User Authentication
- Cloud Database Integration

---

## 🎯 Learning Outcomes

Through this project, I strengthened my understanding of:

- Python Programming Fundamentals
- File Handling
- JSON Data Management
- Exception Handling
- Modular Code Design
- Command-Line Application Development
- Problem Solving
- Clean Coding Practices

---

## 👩‍💻 Author

**Aayushi Kumari**

B.Tech Computer Science Engineering (AI & ML)

Python Development Intern

GitHub: https://github.com/Aayushikumari1006

LinkedIn: https://www.linkedin.com/in/aayushi-kumari-a9543a381

---

## 📄 License

This project was developed for educational and internship purposes as part of the **Codveda Technology Python Development Internship**.