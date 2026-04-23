s = input("Enter string: ")
freq = {}

# Count frequency
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)