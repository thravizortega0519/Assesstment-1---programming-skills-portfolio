month = {'Jan':31,'Feb':28,'Mar':31,'Apr':30,'May':31,'Jun':30,'Jul':31,'Aug':31,'Sept':30,'Oct':31,'Nov':30,'Dec':31}
# stores months with their number of days

name = input("Choose a month: ")
# asks the user to type a month (example: Jan)

for i in month:
    if i == name:
        print("The number of days in", name, "are", month.get(name))
# checks if the user’s month is in the list
# then shows how many days that month has
