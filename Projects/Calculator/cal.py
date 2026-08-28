history_file = "history.txt"

def save_history(entry):
    with open(history_file, "a") as f:
        f.write(entry + "\n")

def show_history():
    try:
        with open(history_file, "r") as f:
            print("\n--- Calculation History ---")
            print(f.read())
    except FileNotFoundError:
        print("No history yet.")

def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return abs(n1 - n2)

def multi(n1, n2):
    return n1 * n2

def div1(n1, n2):
    try:
        return n1 % n2
    except ZeroDivisionError:
        print("Please don't enter 0 as divisor.")

def div2(n1, n2):
    try:
        return n1 // n2
    except ZeroDivisionError:
        print("Please don't enter 0 as divisor.")

def div3(n1, n2):
    try:
        return (n1 // n2, n1 % n2)
    except ZeroDivisionError:
        print("Please don't enter 0 as divisor.")

def main():
    while True:   # MENU LOOP
        print("\n--- CALCULATOR MENU ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Show History")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))
            
            if choice == 0:
                print("Exiting... Goodbye!")
                break

            elif choice == 1:
                num1 = int(input("Enter 1st number: "))
                num2 = int(input("Enter 2nd number: "))
                ans = add(num1, num2)
                print("Answer:", ans)
                save_history(f"{num1} + {num2} = {ans}")

            elif choice == 2:
                num1 = int(input("Enter 1st number: "))
                num2 = int(input("Enter 2nd number: "))
                ans = sub(num1, num2)
                print("Answer:", ans)
                save_history(f"|{num1} - {num2}| = {ans}")

            elif choice == 3:
                num1 = int(input("Enter 1st number: "))
                num2 = int(input("Enter 2nd number: "))
                ans = multi(num1, num2)
                print("Answer:", ans)
                save_history(f"{num1} * {num2} = {ans}")

            elif choice == 4:
                num1 = int(input("Enter 1st number: "))
                num2 = int(input("Enter 2nd number: "))
                choice2 = int(input("1: Remainder, 2: Quotient, 3: Both: "))
                if choice2 == 1:
                    ans = div1(num1, num2)
                    print("Remainder:", ans)
                    save_history(f"{num1} % {num2} = {ans}")
                elif choice2 == 2:
                    ans = div2(num1, num2)
                    print("Quotient:", ans)
                    save_history(f"{num1} // {num2} = {ans}")
                elif choice2 == 3:
                    q, r = div3(num1, num2)
                    print(f"Quotient: {q}, Remainder: {r}")
                    save_history(f"{num1} // {num2} = {q}, {num1} % {num2} = {r}")

            elif choice == 5:
                show_history()

            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Please enter numbers only.")
        except TypeError:
            print("Invalid value.")

if __name__ == "__main__":
    main()
