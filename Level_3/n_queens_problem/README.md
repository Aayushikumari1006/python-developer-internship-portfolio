# ♛ N-Queens Problem Solver

A Python-based console application that solves the classic **N-Queens Problem** using the **Backtracking Algorithm**. The program generates all possible valid arrangements of queens on an **N × N chessboard**, displays every solution, saves them to a text file, and provides execution statistics.

This project was developed as part of the **Codveda Technologies Python Development Internship (Level 3 - Task 3).**

---

## 📌 Project Information

- **Project:** N-Queens Problem Solver
- **Internship:** Codveda Technologies
- **Level:** Level 3
- **Task:** Task 3
- **Language:** Python 3

---

## ✨ Features

- Solve the N-Queens Problem using Backtracking
- 2D Chessboard Representation
- Safe Queen Placement Validation
- Display All Possible Solutions
- Save Solutions to `solutions.txt`
- Execution Time Statistics
- Menu-Driven Console Interface
- Input Validation
- Clean and Modular Code Structure

---

## 📂 Project Structure

```
n_queens_problem/
│
├── main.py
├── solutions.txt
├── README.md
└── screenshots/
    ├── home-menu.png
    ├── solve-n4.png
    ├── statistics.png
    └── exit.png
```

---

## ⚙️ Requirements

- Python 3.8 or above

No external libraries are required.

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone <repository-url>
```

2. Open the project directory

```bash
cd n_queens_problem
```

3. Run the program

```bash
python main.py
```

---

## 📸 Application Screenshots

### 🏠 Main Menu

![Home Menu](screenshots/home-menu.png)

---

### ♛ Solving the N-Queens Problem (N = 4)

![Solve N4](screenshots/solve-n4.png)

---

### 📊 Execution Statistics

![Statistics](screenshots/statistics.png)

---

### 👋 Exit Screen

![Exit](screenshots/exit.png)

---

## 📄 Output

The generated solutions are automatically saved to:

```
solutions.txt
```

Each solution is stored in a readable chessboard format.

---

## 🧠 Algorithm Used

This application uses the **Backtracking Algorithm**.

The algorithm:

- Places queens row by row.
- Checks whether the current position is safe.
- Backtracks whenever a conflict occurs.
- Continues until all valid solutions are generated.

---

## 🎯 Learning Outcomes

Through this project, the following concepts were implemented:

- Backtracking Algorithm
- Recursion
- 2D Lists
- File Handling
- Functions
- Input Validation
- Time Measurement
- Modular Programming

---

## 🚀 Future Enhancements

- Graphical User Interface (GUI)
- Animated Backtracking Visualization
- Save Solutions as PDF
- Export Chessboard as Image
- Support Larger Board Sizes

---

## 👩‍💻 Author

**Aayushi Kumari**

Python Development Intern

Codveda Technologies

---

## 📜 License

This project is developed for educational and internship purposes.