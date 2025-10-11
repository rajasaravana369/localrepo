# Opening the sample.txt file


#Task 1: Read a File and Handle Errors


try:
    with open("sample.txt", "r") as file:
        for i, line in enumerate(file, start=1):
            print(f"Line {i}: {line.strip()}")
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")


#Task 2: Write and Append Data to a File

# 1. user input of data

try:
    file=open("output.txt","w")
    print('Enter text to write to the file:')
    a=input()
    file.write(a+"\n")
    file.close()
    print("Data successfully written to 'output.txt'\n")
except FileNotFoundError:
        print("Error: The file 'output.txt' was not found.")


# Additional Append Data adding

file=open("output.txt","a")
print('Enter Additional text to append:')
append_data=input()
file.write(append_data + '\n')
print("Data successfully appended.\n")
file.close()

#Displaying data in file

file=open("output.txt","r")
open_file = file.read()
print("Final content of output.txt\n",open_file)
file.close()

