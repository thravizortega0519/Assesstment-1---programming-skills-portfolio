password="12345" # correct password to match
i=5 # number of attempts allowed
while i>0:# loop while attempts are more than 0
    attempt=input("\nEnter your password: ")# ask user to enter password
    if attempt == password: # check if input matches password
        print("mabuhay world!!")# print success message
        break;# stop the loop if correct
    else:
        i-=1 # reduce attempts by 1
        print("Your Password is Incorrect." "you have remaining",i)# show tries left