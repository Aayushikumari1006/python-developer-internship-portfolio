# 🔐 File Encryption & Decryption Application

A professional **Python command-line application** developed as part of the **Codveda Technologies Python Development Internship (Level 3 - Task 1)**.

This application securely encrypts and decrypts files using the **Fernet symmetric encryption algorithm** provided by the **Cryptography** library. It enables users to generate encryption keys, encrypt sensitive files, decrypt encrypted data, view file information, and manage encryption resources through an interactive menu-driven interface.

---

## 🚀 Features

- 🔑 Generate a secure encryption key
- 🔒 Encrypt any text file
- 🔓 Decrypt encrypted files
- 💾 Save encrypted data as a binary file
- 📄 Restore decrypted content to a new file
- 📂 View file information
- 🔐 View encryption key information
- 📊 Display application status
- 🗑️ Delete encrypted files
- ❌ Delete encryption keys
- ⚠️ Comprehensive exception handling
- 🖥️ Professional menu-driven command-line interface

---

## 🛠️ Technologies Used

- Python 3
- Cryptography (Fernet)
- OS Module
- Datetime Module

---

## 📁 Project Structure

```text
file_encryption_decryption/
│
├── main.py
├── README.md
├── requirements.txt
├── sample.txt
├── secret.key
├── encrypted_data.bin
├── decrypted_sample.txt
└── screenshots/
    ├── home-menu.png
    ├── generate-key.png
    ├── encrypt-file.png
    ├── decrypt-file.png
    ├── file-information.png
    ├── key-information.png
    ├── application-status.png
    ├── delete-encrypted-file.png
    ├── delete-key.png
    └── exit.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd file_encryption_decryption
```

### 3. Install the required dependency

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

Displays the main navigation menu containing all available encryption and file management options.

![Home Menu](screenshots/home-menu.png)

---

## 🔑 Generate Encryption Key

Creates a secure Fernet encryption key and stores it in `secret.key`.

![Generate Key](screenshots/generate-key.png)

---

## 🔒 Encrypt File

Encrypts the selected file and stores the encrypted output as `encrypted_data.bin`.

![Encrypt File](screenshots/encrypt-file.png)

---

## 🔓 Decrypt File

Decrypts the encrypted file using the stored encryption key and restores the original content.

![Decrypt File](screenshots/decrypt-file.png)

---

## 📄 File Information

Displays useful details such as file name, size, and last modified timestamp.

![File Information](screenshots/file-information.png)

---

## 🔐 Key Information

Shows information about the generated encryption key including file name, size, and creation time.

![Key Information](screenshots/key-information.png)

---

## 📊 Application Status

Displays the current status of the encryption key, encrypted file, and working directory.

![Application Status](screenshots/application-status.png)

---

## 🗑️ Delete Encrypted File

Safely removes the encrypted binary file after user confirmation.

![Delete Encrypted File](screenshots/delete-encrypted-file.png)

---

## ❌ Delete Encryption Key

Deletes the saved encryption key after confirmation.

> **Note:** Once the key is deleted, previously encrypted files cannot be decrypted using this application.

![Delete Key](screenshots/delete-key.png)

---

## 👋 Exit Application

Gracefully closes the application after completing all operations.

![Exit](screenshots/exit.png)

---

## 📄 Sample Files

### sample.txt

A plain text document used as the original file for encryption.

### encrypted_data.bin

Binary file generated after successful encryption.

### decrypted_sample.txt

Recovered file generated after successful decryption.

---

## 🎯 Learning Outcomes

This project helped me gain practical experience in:

- File handling using Python
- Symmetric encryption with the Fernet algorithm
- Secure key generation and management
- Binary file processing
- Exception handling
- Working with external Python libraries
- Building professional command-line applications
- Organizing Python projects using a clean folder structure

---

## 📌 Internship Details

**Organization:** Codveda Technologies

**Internship:** Python Development Internship

**Level:** Level 3

**Task:** Task 1 – Basic File Encryption & Decryption

---

## 👩‍💻 Author

**Aayushi Kumari**

B.Tech Computer Science Engineering (AI & ML)

Python Developer | AI Enthusiast | Cybersecurity Learner

---

## ⭐ Support

If you found this project useful or interesting, consider giving the repository a **⭐ Star** to show your support and appreciation.