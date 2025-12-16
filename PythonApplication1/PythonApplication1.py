#SIMPLE user login
#Open book code
import time
import getpass
import string

def main():
    max_attempts = 3

    while True:

        #Username Validation
        attempts = 0
        while attempts < max_attempts:
            username = input("Please enter a username: ")

            if len(username) < 3:
                print("Your username is less than 5 characters. \n")
                attempts += 1
            elif " " in username:
                print("Your username has whitespaces. \n")
                attempts += 1
            elif  not username.isalnum():
                print("Your username contains a special character. \n")
                attempts += 1
            else:
                break


        #Username should proceed if accepted, but will run a rety after countdown
        if attempts < max_attempts:
            break
        else:
            #countdown before you can try again after max failed attempts was reached
            for i in range(3, 0, -1):
                print(f"You have exceeded your attempts, Try again in {i}...")
                time.sleep(1) 
            print()
         



    while True:
        attempts = 0
        #here we will allow the user to enter their password with special requirements (reset attempts)
        while attempts < max_attempts:
            #we will use the get pass module to hide the password input
            password = getpass.getpass("Please enter a password: ")

            if len(password) < 3:
                print("Your password is less than 5 characters, try again. \n")
                time.sleep(0.1)
                attempts += 1
            elif not any(lower.islower() for lower in password):
                print("your password does not contain a lowercase letter. \n")
                time.sleep(0.1)
                attempts += 1
            elif not any(upper.isupper() for upper in password):
                print("Your password does not contain an uppercase letter, try again. \n")
                time.sleep(0.1)
                attempts += 1
            elif not any(digit.isdigit() for digit in password):
                print("Your password does not contain a number, try again. \n")
                time.sleep(0.1)
                attempts += 1
            elif not any(not char.isalnum() for char in password):
                print("Your password does not contain a special character, try again. \n")
                time.sleep(0.1)
                attempts += 1
            elif " " in password:
                print("Your password has whitespaces. ")
                time.sleep(0.1)
                attempts += 1
            else:
                print("\nUsername and Password accepted. You are now logged in!")
                time.sleep(0.1)
                break

        if attempts < max_attempts:
            #password is accepoted, exit the main loop
            break
        else:
            #countdown before you can try again after max failed attempts was reached
            for i in range(3, 0, -1):
                 print(f"You have exceeded your password attempts, Try again in {i}...")
                 time.sleep(1)
            print ()
            time.sleep(0.1)



if __name__ == "__main__":
    main()


