# Creating and writing to a file using write() and writelines()
file = open("sample.txt", "w")

file.write("Hello World\n")
file.write("Welcome to Python File Handling\n")

lines = ["SANDEEP\n", "GOVERDHAN\n", "DHYANESH\n"]
file.writelines(lines)

file.close()

# Reading the file using read()
file = open("sample.txt", "r")
print("Using read():")
print(file.read())
file.close()

# Reading the file using readline()
file = open("sample.txt", "r")
print("\nUsing readline():")
print(file.readline())   # Reads first line
print(file.readline())   # Reads second line
file.close()

# Reading the file using readlines()
file = open("sample.txt", "r")
print("\nUsing readlines():")
print(file.readlines())
file.close()
