
# READ MODE
f = open("data.txt", "r")

data = f.read()
print("Reading data:")
print(data)

f.close()


# APPEND MODE
f = open("data.txt", "a")

f.write("\nKrishna")

f.close()

print("\nData appended successfully")


# WRITE MODE
f = open("data.txt", "w")

f.write("Mauni")

f.close()

print("\nData written successfully")
