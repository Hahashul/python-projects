#Password Generator Project
# Easy Level - Order not randomised: e.g. 4 letter, 2 symbol, 2 number = JduE&!91
# Hard Level - Order of characters randomised: e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P 
   
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

#Eazy Level - Order not randomised:
def easy():
    password=""
    for alphabets in range (0,nr_letters):
        password += random.choice(letters)
    
    for symbol in range(0,nr_symbols):
        password+=random.choice(symbols)

    for number in range(0,nr_numbers):
        password+=random.choice(numbers)
    
    print(f'Your password is: {password}')

#Hard Level - Order of characters randomised:
def hard():
    password_list=[]
    for alphabets in range (0,nr_letters):
        password_list.append(random.choice(letters))

    for symbol in range(0,nr_symbols):
        password_list.append(random.choice(symbols))

    for number in range(0,nr_numbers):
        password_list.append(random.choice(numbers))


    random.shuffle(password_list)

    password=""
    for char in password_list:
        password+=char

    print(f'Your password is: {password}')
#Main
loop=True
while loop:# To ensure valid input for all prompts
    print("Welcome to the PyPassword Generator!")
    nr_letters = int(input("How many letters would you like in your password?\n"))
    nr_symbols = int(input(f"How many symbols would you like?\n"))
    nr_numbers = int(input(f"How many numbers would you like?\n"))
    security_level = input("Choose the level of security: easy or hard\n").lower()
#Validate input and call respective function
    if security_level == "easy":
        easy()
        loop=False      
    elif security_level == "hard":
        hard()
        loop=False
    else:
        print("Invalid input. Please choose again.")
#End of code