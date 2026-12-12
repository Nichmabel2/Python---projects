filename = input("Filename: ")
try:
    file= open (filename)
    Contacts= file.readlines()
    file.close()
except FileNotFoundError:
    print("I could not find",filename)
    exit()
Clean = []
for C in Contacts:
    C = C.strip(). title()
    if  C not in Clean:
        Clean.append (C)
for name in Clean:
    print(name)
print("Duplicates removed: ",len(Contacts)-len(Clean))
out = open("Clean_names.txt","w")
for name in Clean:
    out.write(name+"\n")
out.close()
print("saved",len(Clean),"names to Clean-names.txt")
