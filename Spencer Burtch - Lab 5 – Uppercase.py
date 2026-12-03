# Spencer Burtch - Lab 5 - Uppercase.py

# Opens a fill called regular.text in read mode.
inputFile = open("regular.txt", "r")

# Read the file contents
contents = inputFile.read()

# Close the input file
inputFile.close()

# Convert contents to uppercase
contents = contents.upper()

# Open uppercase.txt for writing
outputFile = open("uppercase.txt", "w")

# Write the uppercase contents to the output file
outputFile.write(contents)

# Close the output file
outputFile.close()