# read
# append
# write
# functions
# path

import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "experiment.txt")


def create_file():
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        file.write("")
    print(f"File created: {FILE_PATH}")


def write_file():
    text = input("Enter text to save: ")
    with open(FILE_PATH, "a", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Text written to file.")


def read_file():
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            content = file.read()
            if content:
                print("\nFile content:")
                print(content)
            else:
                print("The file is empty.")
    except FileNotFoundError:
        print("File does not exist. Create it first.")


def main():
    while True:
        try:
            choice = int(input("Press 1 to create\nPress 2 to write\nPress 3 to read\nPress 4 to exit\n"))
            if choice == 1:
                create_file()
            elif choice == 2:
                write_file()
            elif choice == 3:
                read_file()
            elif choice == 4:
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please choose 1, 2, 3, or 4.")
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
