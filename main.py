A = 0

while True:
    print("load, add, sub, print, exit")
    command = input("enter command:")
    part = command.split()
    
    if part[0] == "load":
        A = int(part[1])
        print(f"register A = {A}")
    
    elif part[0] == "add":
        A = A + int(part[1])
        print(f"register A = {A}")
        
    elif part[0] == "sub":
        A = A - int(part[1])
        print(f"register A = {A}")
    
    elif part[0] == "print":
        print(f"register A = {A}")
    
    elif part[0] == "exit":
        break
    
    else:
        print("Unknow command")
    