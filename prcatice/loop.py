#Write a Python program to display numbers from 1 to 20, excluding multiples of 4 using continue
for i in range(1,21):
    if i % 4==0:
        continue
    else:
        print(i)
print()
#Write a program to display numbers from 51 to 70, excluding multiples of 3 using continue.
for i in range(51,71):
    if i %3==0:
        continue
    print(i)