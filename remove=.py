filehand = open("PythonpackagesList.txt")
l = []
for line in filehand:
    line = line.rstrip()
    line = line.split("=")
    l.append(line[0])

filehand.close()
filehand = open("PythonpackageListwithout=.txt", "w")
for line in l:
    filehand.write(line + "\n")
filehand.close()
print("I am done removing = from the PythonpackagesList.txt file and saved it to PythonpackageListwithout=.txt")
print("You can now use this file to install packages without the = sign.")