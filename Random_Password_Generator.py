import random
import string

def password_generator(length):
    characters:str=string.ascii_letters+string.digits
    password:str=""
    for i in range(length):
        password+=random.choice(characters)
    
    return password

def main():
    print("*****Welcome to password generator program*****")
    length:int=int(input("Enter the password length:"))
    print("Your password:",password_generator(length))

if __name__=="__main__":
    main()