import os

txtFile = open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "wt")#this will open the file in write mode, and if the file does not exist, it will be created
txtFile.write("Hello, World!")#this will write the string "Hello, World!" to the file
txtFile.close()

txtFile = open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "rt")#this will open the file in read mode
print(txtFile.read())#this will read the entire content of the file
txtFile.close()

txtFile = open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "rt")
print(txtFile.read(5))#this will read the first 5 characters of the file
txtFile.close()

with open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "w") as f:#this will overwrite the content of the file with the new string, and automatically close it after the block of code is executed
  f.write("Woops! I have deleted the content!")

with open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt") as f:#open and read the file after the overwriting
  print(f.read())

with open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "a") as txtFile:#this will open the file in append mode and automatically close it after the block of code is executed
    txtFile.write("\nThis is a new line. \nThis file has more content written by Sbusiso Dladla")#this will write a new line to the file

with open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "a") as txtFile:
    txtFile.write("\n" + input("Enter a new line to add to the file: "))#this will prompt the user to enter a new line to add to the file

with open("C:/Users/Sbusiso Dladla/Desktop/myfile.txt", "rt") as txtFile:
    print(txtFile.read())#this will read the entire content of the file, including the new line that was added

os.remove("C:/Users/Sbusiso Dladla/Desktop/myfile.txt")#this will delete the file from the specified path

if os.path.exists("C:/Users/Sbusiso Dladla/Desktop/myfile.txt"):#this will check if the file exists before trying to delete it
    os.remove("C:/Users/Sbusiso Dladla/Desktop/myfile.txt")
else:
    print("The file does not exist")

if os.path.exists("C:/Users/Sbusiso Dladla/Desktop/myfolder"):#this will check if the folder exists before trying to delete it
    os.rmdir("C:/Users/Sbusiso Dladla/Desktop/myfolder")#this will delete the folder from the specified path, but only if it is empty
else:
    print("The folder does not exist")