#Spencer Burtch - Lab 5

# Defining a function to write a temperature conversion table to a text file
def writeTempTable():
    #opens a file called temp Conv. txt in write mode
    #The file is created if it does not exist, and it if it already does, it will be overwritten
    #the write function is used to write the header and the temperature conversion data to the file
    #The format method is used to format the output so that the colums are aligned and the numbers are displayed. 

    with open("tempConv.txt", "w") as outputFile:
         #The \n adds a newline so the next output starts on the next line.
        outputFile.write("{:>10}{:>10}\n".format("Fahrenheit", "Celsius"))
        #The for loop iterates over a range of fahrenheit values from -300 to 212. It will use the caluclations to convert fahrenheit to celsius
        for fahrenheit in range(-300, 213):
            celsius = (fahrenheit - 32) * 5 / 9
        #The outputFile.write() command writes data to the file. The format() method inserts the values stored in fahrenheit and celsius into the string
        #while {:10.3f} formats each value as a floating-point number with three decimal places and aligns it within a field 10 characters wide.
        #The \n command moves the next output to a new line, creating a neatly organized temperature conversion table in the file.
            outputFile.write("{:10.3f}{:10.3f}\n".format(fahrenheit, celsius))


writeTempTable()
