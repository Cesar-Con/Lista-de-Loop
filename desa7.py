print("Calculadora Fatorial")

num7 = int(input("Digite o numero inteiro positivo para calcular fatorial :"))

fat7 = 1

if num7 < 0 :
    print("numero negativo")

elif num7 == 0 :
    print("o fatorial de 0 é 1")

else:
    con7 = 1
    while con7 <= num7 :
        fat7 *= con7 
        con7 += 1
        print("O fatorial de ", num7 , "é igual a " , fat7)