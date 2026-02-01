import hashlib

# -------REGISTER-------
username = input("Create username: ")
password = input("Create password: ")

#Converting the password into hash
password_bytes = password.encode()

#hash password
hashed_password = hashlib.sha256(password_bytes).hexdigest()

stored_username = username
stored_hashed_password = hashed_password

print("\nRegistration successful!\n")

#-------LOGIn-------
login_username = input("Enter username: ")
login_password = input("Enter password: ")

login_password_bytes = login_password.encode()
login_hashed = hashlib.sha256(login_password_bytes).hexdigest()

if login_username == stored_username and login_hashed ==stored_hashed_password:
    print("Login is successful")
else:
    print("Login is unsuccessful")
