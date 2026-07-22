# Create basic file program first, then commit

print("\n--------------------------")
print("File Writing Program")

print("Type something to your file.")
FILE_CONTENT = input()

print("Give your file a name: ")
FILE_NAME = input()

with open(FILE_NAME + ".txt", "w") as file:
    file.write(FILE_CONTENT)
    print(f"File '{FILE_NAME}+.txt' has been created.")