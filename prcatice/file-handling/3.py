#Read a file and print the total number of characters.
with open("sample.txt") as f:
    data = f.read()
    print("number of characters in the file:",len(data))