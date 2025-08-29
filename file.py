def file_read_write():
    input_file = input("Enter the name of the file to read: ")
    try:
        with open(input_file, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return
    except PermissionError:
        print(f" Error: You don’t have permission to read '{input_file}'.")
        return
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return
    modified_content = content.upper()
    output_file = input("Enter the name of the new file to write: ")
    try:
        with open(output_file, "w") as f:
            f.write(modified_content)
        print(f" Modified content written successfully to '{output_file}'")
    except Exception as e:
        print(f" Error while writing to file: {e}")
file_read_write()
