print ("=" * 50)
print ("Smart Login System")
print ("=" * 50)
print ("Welcome! Please Login to continue")
print ("=" * 50)

# System Credentials
system_username = "admin"
system_password = "Admin123"

# Login Attempts
attempts = 3

while attempts > 0:
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if username == system_username and password == system_password:
        print ("\n Login Successful!")
        print ("Welcome, " + username)
        break
    else:
        attempts -= 1
        if attempts > 0:
            print ("\n Login Failed")
            print (f"You have {attempts} attempts left.")
        else:
            print ("\n Your Account Has Been Blocked")
            print ("Please contact the system administrator for assistance.")
