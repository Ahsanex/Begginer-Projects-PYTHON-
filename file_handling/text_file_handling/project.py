def input_function():
    print("Enter your info to add:")
    info = input()
    with open("textfile.txt", "a", encoding="utf-8") as file:
        file.write(info + "\n")

def show_txt_file():
    try:
        with open("textfile.txt", "r", encoding="utf-8") as file:
            content = file.read()
            if content:
                print(content)
            else:
                print("File is empty.")
    except FileNotFoundError:
        print("File does not exist yet. Add some text first.")


def main():
    while True:
        choice = int(input("Enter your choice:\n1 for input\n2 for read\n3 for exit\n"))
        if choice == 1:
            input_function()
        elif choice == 2:
            show_txt_file()
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()