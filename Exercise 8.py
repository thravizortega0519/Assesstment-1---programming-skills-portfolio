names=["Jake","Zac","Ian","Ron","Sam","Dave"] # This creates a list named 'names' that contains six names.
find=input("Who are you looking for:? ") # This asks the user to type a name and stores it in the variable 'find'.     

if find in names:  #  This checks if the name the user typed is in the list.
    print(f"{find} Congrats you found it!!") # If the name exists, it prints a message saying the person was found.
else:
    print(f"{find} The person you are looking for is unattended pls try again !!")# If the name is NOT in the list, it prints a message saying the person wasn’t found.
