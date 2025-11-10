f = open("myfile2.txt", "r")  # Open the file in read mode

for line in f.readlines():
    print(line)

f.close()  # Close the file