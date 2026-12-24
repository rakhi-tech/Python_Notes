#Write "Welcome to the magical world of Python" into a file, then reopen it and print the content.

with open("sample.txt","w") as f:
    data = f.write("welcome to the magical world of python")
    print(data)

