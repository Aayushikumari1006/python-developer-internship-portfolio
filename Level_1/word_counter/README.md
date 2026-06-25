# Word Counter

A Python-based Word Counter application that reads a text file, analyzes its content, and displays the total number of words, characters, and lines. The program includes exception handling for invalid file names and empty files, ensuring a smooth user experience.

## Features

* Read content from a text file
* Count total words in the file
* Count total characters in the file
* Count total lines in the file
* Handle file not found errors gracefully
* Validate empty file content
* Analyze multiple files in a single session
* Clean and user-friendly console interface

## Technologies Used

* Python 3
* File Handling
* Functions
* Exception Handling
* String Manipulation
* Loops and Conditional Statements

## Project Structure

```text
Word_Counter/
│
├── word_counter.py
├── sample.txt
├── empty.txt
├── README.md
└── screenshots/
    ├── successful_analysis.png
    ├── file_not_found.png
    ├── empty_file.png
    └── play_again.png
```

## How to Run

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project directory:

```bash
cd Word_Counter
```

3. Run the program:

```bash
python word_counter.py
```

4. Enter the file name when prompted.

## Sample Output

```text
=================================
         WORD COUNTER
=================================

Enter the file name: sample.txt

=================================
       ANALYSIS RESULTS
=================================
Total Words      : 18
Total Characters : 97
Total Lines      : 3
```

## Screenshots

### Successful Analysis

![Successful Analysis](screenshots/successful_analysis.png)

### File Not Found Handling

![File Not Found](screenshots/file_not_found.png)

### Empty File Validation

![Empty File](screenshots/empty_file.png)

### Play Again Feature

![Play Again](screenshots/play_again.png)

## Learning Outcomes

Through this project, I gained practical experience with:

* File handling in Python
* Reading data from text files
* Exception handling using `try-except`
* String manipulation and processing
* Writing reusable functions
* Input validation
* Building user-friendly console applications

## Future Enhancements

* Count sentences and paragraphs
* Display most frequently used words
* Support multiple file formats
* Export analysis results to a file

## Author

**Aayushi Kumari**

Python Development Intern
