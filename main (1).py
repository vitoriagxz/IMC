#Vitória Gabriele Paulino Vieira
#Algoritmo e lógica de programação
#UNIT-PE

print("Bem-vindo ao sistema de cálculo de IMC!")

peso = float(input("Qual o seu peso? "))
altura = float(input("Qual a sua altura? "))

IMC = peso / (altura ** 2)

print("O seu IMC é:", IMC)

if IMC < 18.5:
    print("Classificação: Abaixo do peso")
elif 18.5 <= IMC < 25:
    print("Classificação: Peso normal")
elif 25 <= IMC < 30:
    print("Classificação: Sobrepeso")
elif 30 <= IMC < 35:
    print("Classificação: Obesidade grau I")
elif 35 <= IMC < 40:
    print("Classificação: Obesidade grau II")
else:
    print("Classificação: Obesidade grau III (mórbida)")
