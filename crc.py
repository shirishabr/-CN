
# CRC Program

data = input("Enter the data bits: ")
key = input("Enter the generator: ")

# Append zeros to data
n = len(key) - 1
msg = data + '0' * n

# Perform XOR division
temp = list(msg)

for i in range(len(data)):
    if temp[i] == '1':
        for j in range(len(key)):
            temp[i+j] = str(int(temp[i+j]) ^ int(key[j]))

# Get CRC remainder
remainder = ''.join(temp[-n:])

print("CRC remainder:", remainder)

# Generate transmitted data
codeword = data + remainder
print("Transmitted data:", codeword)

# Receiver side
temp = list(codeword)

for i in range(len(data)):
    if temp[i] == '1':
        for j in range(len(key)):
            temp[i+j] = str(int(temp[i+j]) ^ int(key[j]))

check = ''.join(temp[-n:])

print("Receiver remainder:", check)

if '1' not in check:
    print("No error detected")
else:
    print("Error detected")
