#Print the 3rd line from myfile.txt using readlines().
with open("myfile.txt","w") as f:

    f.write("i am learning python\n ")
    f.write("i am learning in the imcc\n")
    f.write("i live in pune\n")
with open("myfile.txt","r") as f:
    data = f.readlines()
    print("third line of the file:",data[2])
