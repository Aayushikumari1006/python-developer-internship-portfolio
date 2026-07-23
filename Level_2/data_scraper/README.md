# 📚 Data Scraper Application

A professional command-line **Python Data Scraper** developed as part of the **Codveda Technologies Python Development Internship (Level 2 - Task 2)**.

This application uses **Requests** and **BeautifulSoup** to scrape book information from the **Books to Scrape** website, extract relevant product details, and store them in a CSV file. It also provides additional features such as searching saved records, viewing statistics, and managing scraped data through an interactive menu-driven interface.

---

## 🚀 Features

- 🌐 Scrape book information from a live website
- 📖 Extract book title, price, rating, and availability
- 💾 Save scraped data into a CSV file
- 📂 View previously saved data
- 🔍 Search books by title
- 📊 View scraping statistics
- 🗑️ Clear saved CSV data
- ⚠️ Exception handling for network and file operations
- 🖥️ User-friendly menu-driven interface

---

## 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- CSV Module
- OS Module
- Datetime Module

---

## 📁 Project Structure

```
data_scraper/
│
├── main.py
├── requirements.txt
├── scraped_data.csv
├── README.md
└── screenshots/
    ├── home-menu.png
    ├── scraping.png
    ├── scraped-results.png
    ├── search-book.png
    ├── statistics.png
    ├── clear-data.png
    └── exit.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project folder

```bash
cd data_scraper
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

---

# 📸 Application Screenshots

## 🏠 Home Menu

Displays the main navigation menu.

![Home Menu](screenshots/home-menu.png)

---

## 🌐 Scraping Book Data

Fetching book information from the website.

![Scraping](screenshots/scraping.png)

---

## 📖 Scraped Book Details

Displays the extracted product information.

![Scraped Results](screenshots/scraped-results.png)

---

## 🔍 Search Book

Search for a book using its title.

![Search Book](screenshots/search-book.png)

---

## 📊 Statistics Dashboard

Displays scraping statistics and summary.

![Statistics](screenshots/statistics.png)

---

## 🗑️ Clear Saved Data

Confirmation before deleting saved CSV records.

![Clear Data](screenshots/clear-data.png)

---

## 👋 Exit Application

Gracefully exits the application.

![Exit](screenshots/exit.png)

---

## 📄 Sample CSV Output

| Title | Price | Rating | Availability |
|------|------|------|------|
| A Light in the Attic | £51.77 | ⭐⭐⭐ | In Stock |
| Sapiens | £54.23 | ⭐⭐⭐⭐⭐ | In Stock |
| Sharp Objects | £47.82 | ⭐⭐⭐⭐ | In Stock |

---

## 🎯 Learning Outcomes

During this project, I gained practical experience in:

- Working with HTTP requests using Requests
- Parsing HTML using BeautifulSoup
- Extracting structured data from web pages
- Reading and writing CSV files
- Handling exceptions in Python
- Building interactive menu-driven applications
- Organizing Python projects using a professional folder structure

---

## 📌 Internship Details

**Organization:** Codveda Technologies

**Internship:** Python Development Internship

**Level:** Level 2

**Task:** Task 2 – Data Scraper

---

## 👩‍💻 Author

**Aayushi Kumari**

B.Tech Computer Science Engineering (AI & ML)

Python Developer | AI Enthusiast | Cybersecurity Learner

---

⭐ If you found this project helpful, consider giving it a star!