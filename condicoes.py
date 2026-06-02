Maior_idade = 18
idade_especial = 16

idade = int(input("Digite a sua idade: "))
print("Sua idade é: ", idade)

if idade >= Maior_idade:
    print("Você é maior de idade.")
else:
       print("Você é menor de idade.")
       
if idade >= Maior_idade:
       print("Maior idade, pode tirar CNH")
elif idade == idade_especial:
       print("Pode fazer aulas teóricas, mas não pode fazer aulas práticas")
else:
    print("Você é menor de idade.")
    
    