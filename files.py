def count_words_in_file(filename):
    """
    Reads a text file and counts the number of words in it.

    Parameters:
        filename (str): Path to the text file.

    Returns:
        int: Number of words in the file.

    Handles:
        FileNotFoundError: Prints a friendly message if the file does not exist.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
            words = text.split()  # Split by any whitespace
            return len(words)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return 0


def write_strings_from_file_to_output(input_filename, output_filename="output.txt"):
    """
    Reads a list of strings from a text file and writes each string to a new line
    in another file (output.txt by default).

    Parameters:
        input_filename (str): Name of the file to read strings from.
        output_filename (str): Name of the file to write the strings to.

    Handles:
        FileNotFoundError: Prints a friendly message if the input file does not exist.
    """
    try:
        with open(input_filename, "r", encoding="utf-8") as infile:
            lines = infile.read().splitlines()  # Read each line as a string

        with open(output_filename, "w", encoding="utf-8") as outfile:
            for line in lines:
                outfile.write(line + "\n")  # Ensure each string is on its own line

        print(f"Strings from '{input_filename}' have been written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")


# ---------------- Example Usage ----------------

# 1️⃣ Count words in a file
input_file = input("Enter the filename to count words: ")
num_words = count_words_in_file(input_file)
print(f"Number of words in '{input_file}': {num_words}")

print("\n----------------------------------\n")

# 2️⃣ Write strings from a text file to output.txt
source_file = input("Enter the filename to read strings from: ")
write_strings_from_file_to_output(source_file)
