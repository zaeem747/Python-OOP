file = open("data_3.txt","r+")

content = file.read()
file.write("\nNew Data Added")
print(content)
file.close()