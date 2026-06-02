conta_normal = True
conta_universitaria = False

saldo = 2000
saque = 200
cheque_especial = 450

if conta_normal:
    if saldo >= saque:
        print("Saque realizado com sucesso!")       
    elif saldo + cheque_especial >= saque:              
        print("Saque realizado com cheque especial!")
    else: 
           print("Saldo insuficiente para realizar o saque.")
elif conta_universitaria:
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    else:
        print("Saldo insuficiente para realizar o saque.")  

