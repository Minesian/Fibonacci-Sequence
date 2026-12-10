# Made by Minesian. Github: github.com/Minesian

# digit limit
import sys
sys.set_int_max_str_digits(0)
# WARNING: these numbers get very big very quick, entering large numbers ( > 500) might lag or crash your pc. you can edit 0 to any integer larger than 640 to put a limit.

# fibonacci function
def fibonacci():

# variables
    n1 = 0
    n2 = 1
    sequence = [n1]

# error handling
    try:
        terms = int(input("Enter a positive integer: "))
    except ValueError:
        print("Invalid input. Enter a positive integer.")
        return

    if terms <= 0:
        print("Invalid number of terms. Enter a positive integer.")
        return

# fibonacci number calculator
    for i in range (2, terms):
        while i < terms:
            n = n1 + n2
            n1 = n2
            n2 = n
            i += 1
            sequence.append(n1)

    print("Sequence: ", sequence)
    print("Terms: ", terms)

#redo
running = True

while running:

    fibonacci()

    while True:
        again = input("Replay? (y/n): ")
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
