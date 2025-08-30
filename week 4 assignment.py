# This program reads content from a user-specified file,
# modifies the content, and writes the result to a new file.
# It also includes error handling for cases where the input file does not exist.

def process_file():
    """
    Prompts the user for a filename, reads its content, modifies it,
    and writes the result to an output file.
    """

    # Ask the user for the name of the file they want to read.
    input_filename = input("Please enter the name of the file to read: ")
    output_filename = "modified_" + input_filename

    # Use a try-except block to gracefully handle potential errors,
    # specifically if the file doesn't exist.
    try:
        # The 'with' statement is the preferred way to handle files in Python.
        # It ensures that the file is automatically closed, even if errors occur.
        with open(input_filename, 'r') as infile:
            # Read the entire content of the file into a single string.
            original_content = infile.read()
            print(f"\nSuccessfully read content from '{input_filename}'.")

        # --- File Modification Logic ---
        # A simple modification: count the words and convert the text to uppercase.
        word_count = len(original_content.split())
        modified_content = original_content.upper()
        
        # You could add more complex modifications here, for example:
        # modified_content = original_content.replace("old_word", "new_word")

        # Now, write the modified content to a new file.
        with open(output_filename, 'w') as outfile:
            # Write a header with some summary information.
            outfile.write(f"--- Processed File: {input_filename} ---\n")
            outfile.write(f"Word Count: {word_count}\n\n")
            # Write the modified content.
            outfile.write(modified_content)

        print(f"Successfully wrote modified content to '{output_filename}'.")

    # The 'except' block catches the FileNotFoundError.
    # This ensures the program doesn't crash if the file is not found.
    except FileNotFoundError:
        print(f"\nError: The file '{input_filename}' was not found.")
        print("Please check the filename and try again.")
    
    # Catch any other potential exceptions during file handling.
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Call the function to run the program.
process_file()