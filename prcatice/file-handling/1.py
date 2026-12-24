#Write a program to open sample.txt and print only the first line.
with open("sample.txt","r") as f:
    data =f.readline()
    print(data)