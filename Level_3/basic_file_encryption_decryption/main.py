"""
===========================================================
           FILE ENCRYPTION & DECRYPTION APPLICATION
===========================================================

Codveda Technologies
Python Development Internship

Level 3 - Task 1

Author: Aayushi Kumari

Description:
A command-line application that securely encrypts and
decrypts files using the Fernet symmetric encryption
algorithm from the cryptography library.

===========================================================
"""


# =========================================================
# IMPORT MODULES
# =========================================================

import os
from datetime import datetime

from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken


# =========================================================
# CONSTANTS
# =========================================================

KEY_FILE = "secret.key"

ENCRYPTED_FILE = "encrypted_data.bin"


# =========================================================
# DISPLAY UTILITIES
# =========================================================

def print_separator():
    """
    Print a separator line.
    """

    print("-" * 70)


def print_heading(title):
    """
    Display a formatted heading.
    """

    print_separator()

    print(
        title.center(70)
    )

    print_separator()


# =========================================================
# KEY MANAGEMENT
# =========================================================

def generate_key():
    """
    Generate a new encryption key and save it.
    """

    key = Fernet.generate_key()

    with open(
        KEY_FILE,
        "wb"
    ) as key_file:

        key_file.write(key)

    print(
        "\nEncryption key generated successfully."
    )

    print(
        f"Key saved as: {KEY_FILE}"
    )


def load_key():
    """
    Load the encryption key.
    """

    if not os.path.exists(KEY_FILE):

        print(
            "\nEncryption key not found."
        )

        print(
            "Please generate a key first."
        )

        return None

    with open(
        KEY_FILE,
        "rb"
    ) as key_file:

        key = key_file.read()

    return key


# =========================================================
# FILE VALIDATION
# =========================================================

def validate_file(file_path):
    """
    Check whether the given file exists.
    """

    if not os.path.exists(file_path):

        print(
            "\n[ERROR] File does not exist."
        )

        return False

    return True


# =========================================================
# FILE INFORMATION
# =========================================================

def display_file_information(file_path):
    """
    Display information about a file.
    """

    if not validate_file(file_path):

        return

    size = os.path.getsize(file_path)

    modified_time = os.path.getmtime(file_path)

    modified_time = datetime.fromtimestamp(
        modified_time
    )

    print_heading(
        "FILE INFORMATION"
    )

    print(
        f"File Name      : {os.path.basename(file_path)}"
    )

    print(
        f"File Size      : {size} bytes"
    )

    print(
        "Last Modified  : "
        f"{modified_time.strftime('%d-%m-%Y %H:%M:%S')}"
    )

# =========================================================
# FILE ENCRYPTION
# =========================================================

def encrypt_file():
    """
    Encrypt a text file using the Fernet algorithm.
    """

    print_heading(
        "FILE ENCRYPTION"
    )

    key = load_key()

    if key is None:

        return

    file_path = input(
        "Enter the path of the file to encrypt: "
    ).strip()

    if not validate_file(file_path):

        return

    try:

        with open(
            file_path,
            "rb"
        ) as file:

            file_data = file.read()

        print(
            "\nReading file..."
        )

        cipher = Fernet(key)

        encrypted_data = cipher.encrypt(
            file_data
        )

        with open(
            ENCRYPTED_FILE,
            "wb"
        ) as encrypted_file:

            encrypted_file.write(
                encrypted_data
            )

        print(
            "\nFile encrypted successfully."
        )

        print(
            f"Encrypted file saved as: {ENCRYPTED_FILE}"
        )

        print(
            f"Original Size : {len(file_data)} bytes"
        )

        print(
            f"Encrypted Size: {len(encrypted_data)} bytes"
        )

    except PermissionError:

        print(
            "\n[ERROR] Permission denied while accessing the file."
        )

    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )


# =========================================================
# ENCRYPTED FILE VALIDATION
# =========================================================

def encrypted_file_exists():
    """
    Verify that an encrypted file is available.
    """

    if not os.path.exists(
        ENCRYPTED_FILE
    ):

        print(
            "\nEncrypted file not found."
        )

        print(
            "Please encrypt a file first."
        )

        return False

    return True

# =========================================================
# FILE DECRYPTION
# =========================================================

def decrypt_file():
    """
    Decrypt an encrypted file using the saved key.
    """

    print_heading(
        "FILE DECRYPTION"
    )

    key = load_key()

    if key is None:

        return

    if not encrypted_file_exists():

        return

    output_file = input(
        "Enter output file name (example: decrypted_sample.txt): "
    ).strip()

    if output_file == "":

        output_file = "decrypted_sample.txt"

    try:

        with open(
            ENCRYPTED_FILE,
            "rb"
        ) as encrypted_file:

            encrypted_data = encrypted_file.read()

        print(
            "\nDecrypting file..."
        )

        cipher = Fernet(key)

        decrypted_data = cipher.decrypt(
            encrypted_data
        )

        with open(
            output_file,
            "wb"
        ) as file:

            file.write(
                decrypted_data
            )

        print(
            "\nFile decrypted successfully."
        )

        print(
            f"Decrypted file saved as: {output_file}"
        )

        print(
            f"Recovered Size : {len(decrypted_data)} bytes"
        )

    except InvalidToken:

        print(
            "\n[ERROR] Invalid encryption key."
        )

        print(
            "Unable to decrypt the file."
        )

    except PermissionError:

        print(
            "\n[ERROR] Permission denied while writing the file."
        )

    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )


# =========================================================
# KEY INFORMATION
# =========================================================

def view_key_information():
    """
    Display information about the stored encryption key.
    """

    print_heading(
        "KEY INFORMATION"
    )

    if not os.path.exists(
        KEY_FILE
    ):

        print(
            "No encryption key found."
        )

        return

    key_size = os.path.getsize(
        KEY_FILE
    )

    modified_time = datetime.fromtimestamp(
        os.path.getmtime(KEY_FILE)
    )

    print(
        f"Key File       : {KEY_FILE}"
    )

    print(
        f"Key Size       : {key_size} bytes"
    )

    print(
        "Created/Modified : "
        f"{modified_time.strftime('%d-%m-%Y %H:%M:%S')}"
    )


# =========================================================
# FILE EXISTENCE CHECK
# =========================================================

def file_exists(file_path):
    """
    Return True if the file exists.
    """

    return os.path.isfile(
        file_path
    )

# =========================================================
# FILE MANAGEMENT
# =========================================================

def delete_encrypted_file():
    """
    Delete the encrypted file from the system.
    """

    print_heading(
        "DELETE ENCRYPTED FILE"
    )

    if not encrypted_file_exists():

        return

    choice = input(
        "Are you sure you want to delete the encrypted file? (Y/N): "
    ).strip().lower()

    if choice != "y":

        print(
            "\nOperation cancelled."
        )

        return

    try:

        os.remove(
            ENCRYPTED_FILE
        )

        print(
            "\nEncrypted file deleted successfully."
        )

    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )


# =========================================================
# KEY MANAGEMENT
# =========================================================

def delete_encryption_key():
    """
    Delete the stored encryption key.
    """

    print_heading(
        "DELETE ENCRYPTION KEY"
    )

    if not os.path.exists(
        KEY_FILE
    ):

        print(
            "\nEncryption key not found."
        )

        return

    choice = input(
        "Deleting the key will make existing encrypted files impossible to decrypt.\nContinue? (Y/N): "
    ).strip().lower()

    if choice != "y":

        print(
            "\nOperation cancelled."
        )

        return

    try:

        os.remove(
            KEY_FILE
        )

        print(
            "\nEncryption key deleted successfully."
        )

    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )


# =========================================================
# FILE INFORMATION
# =========================================================

def show_file_information():
    """
    Display information about any file.
    """

    print_heading(
        "FILE INFORMATION"
    )

    file_path = input(
        "Enter file path: "
    ).strip()

    if not validate_file(
        file_path
    ):

        return

    display_file_information(
        file_path
    )


# =========================================================
# APPLICATION STATUS
# =========================================================

def application_status():
    """
    Display current application status.
    """

    print_heading(
        "APPLICATION STATUS"
    )

    if os.path.exists(
        KEY_FILE
    ):

        print(
            "Encryption Key    : Available"
        )

    else:

        print(
            "Encryption Key    : Not Available"
        )

    if os.path.exists(
        ENCRYPTED_FILE
    ):

        print(
            "Encrypted File    : Available"
        )

    else:

        print(
            "Encrypted File    : Not Available"
        )

    print(
        f"Working Directory : {os.getcwd()}"
    )

# =========================================================
# MENU
# =========================================================

def display_menu():
    """
    Display the main application menu.
    """

    print_heading(
        "FILE ENCRYPTION & DECRYPTION"
    )

    print("1. Generate Encryption Key")
    print("2. Encrypt File")
    print("3. Decrypt File")
    print("4. View File Information")
    print("5. View Key Information")
    print("6. Application Status")
    print("7. Delete Encrypted File")
    print("8. Delete Encryption Key")
    print("9. Exit")

    print_separator()


# =========================================================
# MENU HANDLER
# =========================================================

def process_choice(choice):
    """
    Process the selected menu option.
    """

    if choice == "1":

        generate_key()

    elif choice == "2":

        encrypt_file()

    elif choice == "3":

        decrypt_file()

    elif choice == "4":

        show_file_information()

    elif choice == "5":

        view_key_information()

    elif choice == "6":

        application_status()

    elif choice == "7":

        delete_encrypted_file()

    elif choice == "8":

        delete_encryption_key()

    elif choice == "9":

        print(
            "\nThank you for using the File Encryption & Decryption Application."
        )

        return False

    else:

        print(
            "\nInvalid choice. Please select a valid option."
        )

    return True


# =========================================================
# APPLICATION INTRODUCTION
# =========================================================

def initialize_application():
    """
    Display application introduction.
    """

    print_heading(
        "WELCOME"
    )

    print(
        "File Encryption & Decryption Application"
    )

    print(
        "Codveda Technologies"
    )

    print(
        "Python Development Internship"
    )

    print(
        "Level 3 - Task 2"
    )

    print(
        "\nThis application allows you to:"
    )

    print(
        "• Generate a secure encryption key"
    )

    print(
        "• Encrypt text files"
    )

    print(
        "• Decrypt encrypted files"
    )

    print(
        "• View file and key information"
    )

    print(
        "• Manage encrypted files"
    )

    print_separator()

    input(
        "Press Enter to continue..."
    )

# =========================================================
# HELP MENU
# =========================================================

def display_help():
    """
    Display application usage instructions.
    """

    print_heading(
        "HELP"
    )

    print("1. Generate an encryption key before encrypting files.")
    print("2. Keep the secret.key file safe.")
    print("3. Use the same key to decrypt encrypted files.")
    print("4. Do not delete the key unless it is no longer required.")
    print("5. Encrypted files cannot be recovered without the correct key.")
    print("6. Only text files are recommended for this application.")

    print_separator()


# =========================================================
# APPLICATION SUMMARY
# =========================================================

def display_summary():
    """
    Display a summary of the application's capabilities.
    """

    print_heading(
        "APPLICATION SUMMARY"
    )

    print("Features Available")

    print("------------------------------")

    print("✓ Secure Fernet Encryption")
    print("✓ File Encryption")
    print("✓ File Decryption")
    print("✓ Automatic Key Management")
    print("✓ File Information")
    print("✓ Application Status")
    print("✓ Error Handling")
    print("✓ Professional CLI Interface")

    print_separator()


# =========================================================
# USER CONTINUE PROMPT
# =========================================================

def pause_application():
    """
    Pause execution until the user presses Enter.
    """

    input(
        "\nPress Enter to return to the main menu..."
    )

    print("\n" * 2)


# =========================================================
# STARTUP CHECKS
# =========================================================

def startup_checks():
    """
    Perform startup checks before launching the application.
    """

    print_heading(
        "SYSTEM CHECK"
    )

    if os.path.exists(KEY_FILE):

        print(
            "Encryption Key : Found"
        )

    else:

        print(
            "Encryption Key : Not Found"
        )

    if os.path.exists(ENCRYPTED_FILE):

        print(
            "Encrypted File : Found"
        )

    else:

        print(
            "Encrypted File : Not Found"
        )

    print(
        "\nSystem ready."
    )

    print_separator()

# =========================================================
# MAIN APPLICATION LOOP
# =========================================================

def run_application():
    """
    Execute the main application loop.
    """

    initialize_application()

    startup_checks()

    while True:

        display_menu()

        choice = input(
            "Enter your choice (1-9): "
        ).strip()

        print()

        continue_program = process_choice(
            choice
        )

        if not continue_program:

            break

        pause_application()


# =========================================================
# PROGRAM INFORMATION
# =========================================================

def about_application():
    """
    Display application information.
    """

    print_heading(
        "ABOUT APPLICATION"
    )

    print(
        "Application Name : File Encryption & Decryption"
    )

    print(
        "Internship       : Codveda Technologies"
    )

    print(
        "Level            : Level 3"
    )

    print(
        "Task             : Basic File Encryption/Decryption"
    )

    print(
        "Encryption       : Fernet Symmetric Encryption"
    )

    print(
        "Language         : Python"
    )

    print_separator()


# =========================================================
# FINAL CLEANUP
# =========================================================

def cleanup():
    """
    Perform cleanup before exiting.
    """

    print(
        "\nClosing application..."
    )

    print(
        "Saving session..."
    )

    print(
        "Goodbye!"
    )

# =========================================================
# MAIN FUNCTION
# =========================================================

def main():
    """
    Main function of the application.
    """

    try:

        run_application()

    except KeyboardInterrupt:

        print(
            "\n\nApplication interrupted by the user."
        )

    except Exception as error:

        print(
            f"\nUnexpected Error: {error}"
        )

    finally:

        cleanup()


# =========================================================
# PROGRAM EXECUTION
# =========================================================

if __name__ == "__main__":

    main()


    