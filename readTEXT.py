def readText(file_location):
    filehand = open(file_location)
    return filehand.read()

def extractText(file_location):
    filehand = open(file_location)
    l = []
    for lines in filehand:
        lines = lines.rstrip()
        
        a = [l.append(words) for words in lines.split(" ")]
        print(lines)
    return l

# print(readText())
# print(extractText())
