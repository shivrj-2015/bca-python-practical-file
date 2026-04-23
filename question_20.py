f = open("file.txt", "r")

print(f.read(5))  # read 5 chars
f.seek(0)         # move pointer

print(f.read())

f.close()