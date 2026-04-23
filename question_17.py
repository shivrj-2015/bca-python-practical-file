f = open("file.txt", "r")

print(f.read())       # read all
f.seek(0)

print(f.readline())   # one line
f.seek(0)

print(f.readlines())  # list of lines

f.close()