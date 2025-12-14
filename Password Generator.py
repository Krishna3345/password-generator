import random
letters=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
        'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers=['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols=['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+',
         '[', ']', '{', '}', '|', '\\', ':', ';', '"', "'", '<', '>', '.', '?', '/', '~', '`']
print("Well to password Generator")
L=int(input("How many letters you want in your password:"))
N=int(input("How many numbers you want in your password:"))
S=int(input("How many symbols you want in your password:"))
password=[]
for i in range(1,L+1):
    char=random.choice(letters)
    password+=char
for i in range(1,N+1):
    char=random.choice(numbers)
    password+=char
for i in range(1,S+1):
    char=random.choice(symbols)
    password+=char
print(password)
random.shuffle(password)
print(password)
password_=" "
for char in password:
    password_+=char
print(password_)