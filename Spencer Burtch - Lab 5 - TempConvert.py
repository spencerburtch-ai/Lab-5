def writeTempTable():
    with open("tempConv.txt", "w") as outputFile:
        outputFile.write("{:>10}{:>10}\n".format("Fahrenheit", "Celsius"))

        for fahrenheit in range(-300, 213):
            celsius = (fahrenheit - 32) * 5 / 9
            outputFile.write("{:10.3f}{:10.3f}\n".format(fahrenheit, celsius))


writeTempTable()
