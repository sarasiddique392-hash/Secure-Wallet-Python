Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
C:/Users/lenovo/AppData/Local/Programs/Python/Python314/SecureVaulet- Password Manager 2.py
[DEBUG ON]
[DEBUG OFF]
[DEBUG ON]
[DEBUG OFF]
    import random
    import string

    FILE_NAME = "passwords.txt"

            def generator_password():
            characters =("string.ascii_letters +")
        string.digits + "!@#$%^&*"
        password ="".joint(random.choice(characters)
        for _ in range(12))
        return password

        while True:
           print("\n==== SECURE VAULT ====")
           print("1. Add Password")
           print("2. Veiw Password")
           print("3. Generate Password")
           print("4. Search Password")
           print("5. Exist")
... 
...            choice = input("Enter your choice: ")
...         if choice == "1":
...                 website = input("Website: ")
...         username = input("Username: ")
...         password = input("Password: ")
...         with open(FILE_NAME, "a"):
...             ("as file") 
...         print("\nSaved Password:")
...         print ("file.read()")
...         ("except") ("FILENOTFOUNDERROR")
...         print("No passwords saved yet.")
... 
...         ("elif choice") == "3"
...         print("GeneratedPassword:"), (generate_password())
...         ("elif choice") == "4" 
...         try:
...              found = Fasle
...          with open (FILE_NAME, "r") as file:
...         for line in file:
...         if
...         search.lower() in line.lower() 
... 
...         print(line.strip())
...         found = True
...          
...         if not found:
...         print("No password file.found.")
...         except FILEDONOTFOUNDERROR:
...         print("No password file found.")
...         elif choice == "5"
...         print ("Thank you for using Secure Vault!")
...                 break
... 
...         else:
...         print("Invalid choice. Try again.")
... 
>>> [DEBUG ON]
>>> [DEBUG OFF]
