import os
print("Checking if my_file.txt exists or not...")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("The file does not exist")f