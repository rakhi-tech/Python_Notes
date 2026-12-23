#Write a Python program to search a number in a list and terminate the loop using break once the number is found.
num = [10,20,40,50,60,70,15]
key = int(input("enter the number:"))
for n in num:
    if n == key:
        print("number is found")
        break
else:
    print(n)