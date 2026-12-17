# from datetime import datetime
# import os

# def generate_log(data):
#     # TODO: Implement log generation logic

#     # STEP 1: Validate input
#     # Hint: Check if data is a list

#     # STEP 2: Generate a filename with today's date (e.g., "log_20250408.txt")
#     # Hint: Use datetime.now().strftime("%Y%m%d")

#     # STEP 3: Write the log entries to a file using File I/O
#     # Use a with open() block and write each line from the data list
#     # Example: file.write(f"{entry}\n")

#     # STEP 4: Print a confirmation message with the filename

#     pass




from datetime import datetime


def generate_log(data):
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Data must be a list")

    # STEP 2: Generate a filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write log entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print confirmation
    print(f"Log written to {filename}")

    # STEP 5: Return the filename
    return filename


if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    generate_log(log_data)
