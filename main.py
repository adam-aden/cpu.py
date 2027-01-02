register = {
    "A": 0,
    "B": 0,
    "C": 0,
}

ram = [0] * 10

while True:
    print("load, add, sub, print, exit")
    print("store, read")
    command = input("enter command:")
    part = command.split()
    
    if not part:
        print("Please enter a command!")
        continue
    
    if part[0] in ["load", "add", "sub"]:
        try:
            num = int(part[1])
        
        except IndexError:
            print("error enter part(for example: load 10)")
            continue
        except ValueError:
            print("value error")
            continue
    
    if part[0] == "load":
        print("Availble register:", " ".join(register))
        x = input("enter register:").upper()
        if x in register:
            register[x] = num
                    
            print(f"register {x} = {register[x]}")
        else:
            print("error")
        
    elif part[0] == "add":
        adr = input("enter register:").upper()
        if adr in register:
            register[adr] = register[adr] + num
            print(f"register {adr} = {register[adr]}")
        else:
            print("error")
        
    elif part[0] == "sub":
        ssr = input("enter register:").upper()
        if ssr in register:
            register[ssr] = register[ssr] - num
            print(f"register {ssr} = {register[ssr]}")
        else:
            print("error")
    
    elif part[0] == "print":
        print("Available registers:", ", ".join(register))
        ch = input("enter register:").upper()
        if ch in register:
            print(f"register {ch} = {register[ch]}")
        else:
            print("error")
            
    elif part[0] == "store":
        if len(part) == 3:
            try:
                address = int(part[1])
            
                if 0 <= address < len(ram):
                    
                    reg = part[2].upper()
                    if reg in register:
                        ram[address] = register[part[2]]
                        print(f"copy register{part[2]}: {register[part[2]]} to ram {address}.")
                        print(f"now ram {part[1]}. is {ram[address]}")
                    else:
                        print(f"error register {part[2]} not found")
                else:
                    print("error: ram value is 0-9")
                    
            except ValueError:
                print("enter number at ram address")
        else:
            print("enter again")
            print("example: store 1 A")
            
    elif part[0] == "read":
        pass
    
    
    elif part[0] == "exit":
        break
    
    else:
        print("Unknow command")
    