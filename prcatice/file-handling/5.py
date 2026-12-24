#Add "This is appended text from write your name" to the end of a file without overwriting existing content.
with open("myfile.txt","a") as f:
    data = f.write("this is appended text from your name")
with open("myfile.txt","r") as f:
    print(f.readlines())