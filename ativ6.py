numero = int(input("Deseja ver a tabuada de qual número? "))

print(f"\nTabuada de {numero}:")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} X {i} = {resultado}")