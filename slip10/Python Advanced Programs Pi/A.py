# a) Print a name 'n' times using for loop

name = input("Enter your name: ")
n = int(input("Enter how many times to print: "))

for i in range(n):
    print(name)

# a) Print a name 'n' times using while loop

name = input("Enter your name: ")
n = int(input("Enter how many times to print: "))

count = 0
while count < n:
    print(name)
    count += 1
