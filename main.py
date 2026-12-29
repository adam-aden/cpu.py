register = {
    "A": 0,
    "B": 0,
    "C": 0,
}

while True:
    print("load, add, sub, print, exit")
    command = input("enter command:")
    part = command.split()
    
    if part[0] == "load":
        print("Availble register:", " ".join(register))
        x = input("enter register:").upper()
        if not x in register:
            print("error")
            
        register[x] = int(part[1])
        
        print(f"register {x} = {register[x]}")
    
    elif part[0] == "add":
        adr = input("enter register:").upper()
        
        register[adr] = register[adr] + int(part[1])
        print(f"register {adr} = {register[adr]}")
        
    elif part[0] == "sub":
        ssr = input("enter register:").upper()
        register[ssr] = register[ssr] - int(part[1])
        print(f"register {ssr} = {register[ssr]}")
    
    elif part[0] == "print":
        print("Available registers:", ", ".join(register))
        ch = input("enter register:").upper()
        print(f"register {ch} = {register[ch]}")
    
    elif part[0] == "exit":
        break
    
    else:
        print("Unknow command")
    