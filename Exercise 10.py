def check_even_odd(num):  # Determines whether a number is even or odd
    if num % 2 == 0:  # If the number divided by 2 leaves no remainder, it’s even
        return f"{num} is even."  # Displays that the entered number is even
    else:  # If it’s not even, then it must be odd
        return f"{num} is odd."  # Displays that the number is odd

def main():  # Main function that starts the program
    try:  # Used to handle invalid inputs
        n = int(input("Enter a number: "))  # Prompts the user to enter a number
        print(check_even_odd(n))  # Calls the function and prints whether it’s even or odd
    except ValueError:  # Runs if the user enters a non-numeric value
        print("Please enter a valid number!")  # Tells the user to input a valid number

if __name__ == "__main__":  # Checks if the program is being run directly
    main()  # Executes the main function to start the program
