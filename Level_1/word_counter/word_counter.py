"""Word Counter Program

Reads a text file, counts words, characters, and lines,
and handles file-related exceptions.
"""


def get_file_content():
    """Read and return the content of a valid text file."""
    
    while True:
        try:
            file_name = input("Enter the file name: ")

            with open(file_name, "r") as file:
                content = file.read()

                # Check if the file is empty
                if not content.strip():
                    print("❌ Please provide a file with some content.")
                else:
                    return content

        except FileNotFoundError:
            print("❌ File not found. Please enter a valid file name.")


def get_words(content):
    """Split the file content into individual words."""
    
    return content.split()


def get_words_count(words):
    """Return the total number of words."""
    
    return len(words)


def get_lines(content):
    """Return the total number of lines."""
    
    return len(content.splitlines())


def get_characters(content):
    """Return the total number of characters."""
    
    return len(content)


def display_result(word_count, character_count, line_count):
    """Display the analysis results in a formatted manner."""
    
    print("\n=================================")
    print("       ANALYSIS RESULTS")
    print("=================================")
    print(f"Total Words      : {word_count}")
    print(f"Total Characters : {character_count}")
    print(f"Total Lines      : {line_count}")


# Main program loop
while True:

    print("\n=================================")
    print("         WORD COUNTER")
    print("=================================")

    # Read file content
    content = get_file_content()

    # Perform analysis
    words = get_words(content)
    word_count = get_words_count(words)
    line_count = get_lines(content)
    character_count = get_characters(content)

    # Display results
    display_result(word_count, character_count, line_count)

    # Validate replay choice
    while True:
        again = input("\nDo you want to analyze another file? (Y/N): ").upper()

        if again in ["Y", "N"]:
            break

        print("❌ Please enter Y or N only.")

    if again == "N":
        print("\nThank you for using Word Counter!")
        break