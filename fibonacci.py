# fibonacci function
def fibonacci():

# variables
    n1 = 0
    n2 = 1
    sequence = [n1]

# legal terms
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

# redo
while True:

    fibonacci()

    recon = input("Check another number? (y/n): " ).lower()

    if recon == "n":
        print("Done.")
        break

    elif recon != "y":
        print("Invalid input. Please enter 'y' or 'n'.")
