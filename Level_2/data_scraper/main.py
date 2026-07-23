# ============================================
# DATA SCRAPER APPLICATION
# Codveda Python Internship - Level 2 Task 2
# ============================================

# Part 1: Imports, Configuration and Helper Functions


import requests
from bs4 import BeautifulSoup
import csv
import os
from datetime import datetime


# ============================================
# CONFIGURATION
# ============================================

WEBSITE_URL = "https://books.toscrape.com/"

OUTPUT_FILE = "scraped_data.csv"


# ============================================
# DISPLAY FUNCTIONS
# ============================================

def print_separator():
    """
    Print a separator line for better readability.
    """

    print("-" * 70)



def print_heading(title):
    """
    Display formatted headings.
    """

    print_separator()
    print(title.center(70))
    print_separator()



# ============================================
# FILE INITIALIZATION
# ============================================

def create_csv_file():
    """
    Create CSV file with headers if it does not exist.
    """

    if not os.path.exists(OUTPUT_FILE):

        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(
                [
                    "Title",
                    "Price",
                    "Rating",
                    "Availability",
                    "Scraped Date"
                ]
            )



# ============================================
# NETWORK HANDLING
# ============================================

def fetch_webpage(url):
    """
    Retrieve webpage content using requests.
    """

    try:

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        return response.text


    except requests.exceptions.Timeout:

        print(
            "\n[ERROR] Website request timed out."
        )

    except requests.exceptions.ConnectionError:

        print(
            "\n[ERROR] Unable to connect to website."
        )

    except requests.exceptions.HTTPError:

        print(
            "\n[ERROR] Website returned an invalid response."
        )

    except requests.exceptions.RequestException as error:

        print(
            f"\n[ERROR] {error}"
        )


    return None



# ============================================
# HTML PARSING SETUP
# ============================================

def create_soup(html_content):
    """
    Convert HTML content into BeautifulSoup object.
    """

    if html_content is None:

        return None


    soup = BeautifulSoup(
        html_content,
        "html.parser"
    )


    return soup

# ============================================
# DATA EXTRACTION FUNCTIONS
# ============================================


def convert_rating(rating_class):
    """
    Convert website rating class into numeric rating.
    """

    rating_mapping = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }


    return rating_mapping.get(
        rating_class,
        0
    )



def extract_books(soup):
    """
    Extract book details from webpage HTML.
    """

    books = []


    if soup is None:

        return books


    book_cards = soup.find_all(
        "article",
        class_="product_pod"
    )


    for book in book_cards:

        try:

            # Extract title

            title = book.h3.a[
                "title"
            ]


            # Extract price

            price = book.find(
                "p",
                class_="price_color"
            ).text.strip()


            # Extract availability

            availability = book.find(
                "p",
                class_="instock availability"
            ).text.strip()


            # Extract rating

            rating_element = book.find(
                "p",
                class_="star-rating"
            )


            rating_class = rating_element[
                "class"
            ][1]


            rating = convert_rating(
                rating_class
            )


            book_data = {

                "Title": title,

                "Price": price,

                "Rating": rating,

                "Availability": availability,

                "Scraped Date":
                    datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )

            }


            books.append(
                book_data
            )


        except Exception as error:

            print(
                f"Skipping a book due to error: {error}"
            )


    return books



# ============================================
# PAGINATION SUPPORT
# ============================================


def scrape_multiple_pages(total_pages=3):
    """
    Scrape multiple pages from the website.
    """

    all_books = []


    for page in range(
        1,
        total_pages + 1
    ):


        if page == 1:

            url = WEBSITE_URL


        else:

            url = (
                f"https://books.toscrape.com/catalogue/page-{page}.html"
            )


        print(
            f"\nScraping page {page}..."
        )


        html_content = fetch_webpage(
            url
        )


        soup = create_soup(
            html_content
        )


        books = extract_books(
            soup
        )


        all_books.extend(
            books
        )


    return all_books

# ============================================
# CSV DATA MANAGEMENT
# ============================================


def save_to_csv(books):
    """
    Save scraped book data into CSV file.
    """

    if not books:

        print(
            "\nNo data available to save."
        )

        return


    try:

        file_exists = os.path.exists(
            OUTPUT_FILE
        )


        with open(
            OUTPUT_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:


            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Title",
                    "Price",
                    "Rating",
                    "Availability",
                    "Scraped Date"
                ]
            )


            if not file_exists:

                writer.writeheader()


            writer.writerows(
                books
            )


        print(
            f"\nSuccessfully saved {len(books)} books."
        )

        print(
            f"Data stored in: {OUTPUT_FILE}"
        )


    except PermissionError:

        print(
            "\n[ERROR] Unable to write CSV file."
        )


    except Exception as error:

        print(
            f"\n[ERROR] Saving data failed: {error}"
        )



# ============================================
# DISPLAY SCRAPED DATA
# ============================================


def display_scraped_books(books):
    """
    Display scraped books in terminal.
    """

    print_heading(
        "SCRAPED BOOK DETAILS"
    )


    if not books:

        print(
            "No books found."
        )

        return


    for index, book in enumerate(
        books,
        start=1
    ):

        print(
            f"""
Book No.       : {index}
Title          : {book['Title']}
Price          : {book['Price']}
Rating         : {book['Rating']}/5
Availability   : {book['Availability']}
Scraped Date   : {book['Scraped Date']}
"""
        )

        print_separator()



# ============================================
# VIEW SAVED CSV DATA
# ============================================


def view_saved_data():
    """
    Display previously saved CSV data.
    """

    print_heading(
        "SAVED SCRAPED DATA"
    )


    if not os.path.exists(
        OUTPUT_FILE
    ):

        print(
            "No saved data found."
        )

        return


    try:

        with open(
            OUTPUT_FILE,
            "r",
            encoding="utf-8"
        ) as file:


            reader = csv.DictReader(
                file
            )


            count = 0


            for row in reader:

                count += 1

                print(
                    f"""
Book No.       : {count}
Title          : {row['Title']}
Price          : {row['Price']}
Rating         : {row['Rating']}/5
Availability   : {row['Availability']}
Scraped Date   : {row['Scraped Date']}
"""
                )

                print_separator()



            if count == 0:

                print(
                    "CSV file is empty."
                )


    except Exception as error:

        print(
            f"\n[ERROR] Unable to read CSV: {error}"
        )



# ============================================
# CLEAR OLD DATA
# ============================================


def clear_csv_data():
    """
    Clear previous scraped records.
    """

    print_heading(
        "CLEAR SCRAPED DATA"
    )


    if not os.path.exists(
        OUTPUT_FILE
    ):

        print(
            "No CSV file available."
        )

        return


    confirmation = input(
        "Are you sure you want to delete saved data? (y/n): "
    ).lower()


    if confirmation == "y":

        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:


            writer = csv.writer(
                file
            )


            writer.writerow(
                [
                    "Title",
                    "Price",
                    "Rating",
                    "Availability",
                    "Scraped Date"
                ]
            )


        print(
            "\nCSV data cleared successfully."
        )


    else:

        print(
            "\nOperation cancelled."
        )

# ============================================
# SEARCH FUNCTIONALITY
# ============================================


def search_books():
    """
    Search books from the saved CSV file.
    """

    print_heading(
        "SEARCH BOOKS"
    )


    if not os.path.exists(
        OUTPUT_FILE
    ):

        print(
            "No saved data found."
        )

        return


    keyword = input(
        "Enter book title keyword: "
    ).strip().lower()


    if keyword == "":

        print(
            "Search keyword cannot be empty."
        )

        return


    found = False


    try:

        with open(
            OUTPUT_FILE,
            "r",
            encoding="utf-8"
        ) as file:


            reader = csv.DictReader(
                file
            )


            for row in reader:

                if keyword in row[
                    "Title"
                ].lower():

                    found = True

                    print_separator()

                    print(
                        f"""Title          : {row['Title']}
Price          : {row['Price']}
Rating         : {row['Rating']}/5
Availability   : {row['Availability']}
Scraped Date   : {row['Scraped Date']}
"""
                    )


        if not found:

            print(
                "\nNo matching books found."
            )


    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )



# ============================================
# STATISTICS
# ============================================


def display_statistics():
    """
    Display statistics about the saved data.
    """

    print_heading(
        "SCRAPING STATISTICS"
    )


    if not os.path.exists(
        OUTPUT_FILE
    ):

        print(
            "No saved data available."
        )

        return


    total_books = 0

    available_books = 0

    unavailable_books = 0

    ratings = {
        1: 0,
        2: 0,
        3: 0,
        4: 0,
        5: 0
    }


    try:

        with open(
            OUTPUT_FILE,
            "r",
            encoding="utf-8"
        ) as file:


            reader = csv.DictReader(
                file
            )


            for row in reader:

                total_books += 1


                if "In stock" in row[
                    "Availability"
                ]:

                    available_books += 1

                else:

                    unavailable_books += 1


                rating = int(
                    row["Rating"]
                )


                if rating in ratings:

                    ratings[
                        rating
                    ] += 1


        print(
            f"Total Books Scraped : {total_books}"
        )

        print(
            f"Available Books     : {available_books}"
        )

        print(
            f"Unavailable Books   : {unavailable_books}"
        )

        print_separator()

        print(
            "Ratings Distribution"
        )

        print_separator()


        for rating, count in ratings.items():

            print(
                f"{rating} Star : {count}"
            )


    except Exception as error:

        print(
            f"\n[ERROR] {error}"
        )



# ============================================
# SCRAPING WORKFLOW
# ============================================


def start_scraping():
    """
    Complete scraping workflow.
    """

    print_heading(
        "STARTING DATA SCRAPING"
    )


    html = fetch_webpage(
        WEBSITE_URL
    )


    if html is None:

        return


    soup = create_soup(
        html
    )


    books = extract_books(
        soup
    )


    if books:

        display_scraped_books(
            books
        )

        save_to_csv(
            books
        )

    else:

        print(
            "No book data found."
        )

# ============================================
# MENU SYSTEM
# ============================================


def display_menu():
    """
    Display the main menu.
    """

    print_heading(
        "DATA SCRAPER APPLICATION"
    )

    print("1. Scrape Book Data")
    print("2. View Saved Data")
    print("3. Search Book")
    print("4. View Statistics")
    print("5. Clear Saved Data")
    print("6. Exit")

    print_separator()



# ============================================
# USER CHOICE HANDLER
# ============================================


def process_choice(choice):
    """
    Execute the selected menu option.
    """

    if choice == "1":

        start_scraping()


    elif choice == "2":

        view_saved_data()


    elif choice == "3":

        search_books()


    elif choice == "4":

        display_statistics()


    elif choice == "5":

        clear_csv_data()


    elif choice == "6":

        print(
            "\nThank you for using the Data Scraper Application."
        )

        return False


    else:

        print(
            "\nInvalid choice. Please try again."
        )


    return True



# ============================================
# APPLICATION INITIALIZATION
# ============================================


def initialize_application():
    """
    Prepare the application before execution.
    """

    create_csv_file()

    print_heading(
        "WELCOME"
    )

    print(
        "Books to Scrape Data Scraper"
    )

    

    print(
        "\nThis application allows you to:"
    )

    print(
        "• Scrape book information"
    )

    print(
        "• Save extracted data into CSV"
    )

    print(
        "• Search saved records"
    )

    print(
        "• View statistics"
    )

    print(
        "• Manage scraped data"
    )

    print_separator()

    input(
        "Press Enter to continue..."
    )

# ============================================
# MAIN APPLICATION
# ============================================


def main():
    """
    Main function of the application.
    """

    initialize_application()


    while True:

        display_menu()

        choice = input(
            "Enter your choice (1-6): "
        ).strip()


        continue_program = process_choice(
            choice
        )


        if not continue_program:

            break


        input(
            "\nPress Enter to return to the main menu..."
        )

        print("\n" * 2)


# ============================================
# PROGRAM EXECUTION
# ============================================


if __name__ == "__main__":

    main()