with open("regular.txt", "r", encoding="utf-8") as inputFile:
    contents = inputFile.read()

with open("uppercase.txt", "w", encoding="utf-8") as outputFile:
    outputFile.write(contents.upper())
