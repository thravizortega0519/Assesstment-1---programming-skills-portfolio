#Prompts the user to type their full name
n = (input("Type in your full name: "))

#Prompts the user to type their hometown
h = (input("Type in your hometown: "))

#Uses a while loop to keep asking until a valid number is entered
while True:
    #Asks the user to enter their age
    a = (input("Enter how old you are (Please enter a valid number!): "))
    #Checks if the entered value is a number
    if a.isdigit():
        #Changes the entered age from text to a number
        a = int(a)
        #Stops the loop once the input is valid
        break
    #Runs if the input is not a valid number
    else:
        #Shows an error message if the input is invalid
        print('The input you have typed is invalid. Please enter a valid numerical value.')
        #Repeats the loop until a correct number is entered
        continue

#Stores the collected information in a dictionary
ui = {'Name': n,
      'Hometown': h,
      'Age': a}

#Displays the stored information line by line using one print statement
print('Name:', ui['Name'], '\nHometown:', ui['Hometown'], '\nAge:', ui['Age'])
