def hello():   # Creates a function called 'hello' that displays the word "hello" on the screen
    print("hello") # Prints the word "hello" on the screen
    
def main(): # Creates the main function, which acts as the program’s starting point and runs the 'hello' function
    hello() # Calls the 'hello' function
    
if __name__ == "__main__":  # Verifies if the file is being executed directly (not imported); if so, it runs the 'main' function
    main()# Executes the 'main' function
