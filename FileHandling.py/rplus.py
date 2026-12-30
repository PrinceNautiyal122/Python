file = open(r"C:\Users\Acer\Desktop\Coding\PYTHON\FileHandling.py\file_2.txt", "r+")
content = file.read()

file.write("\nA dded usign r+ mode!")

file.close()

print("File closed")