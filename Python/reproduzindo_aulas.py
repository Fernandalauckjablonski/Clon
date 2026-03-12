# Aula 3:
print("Hello World!")
## estou utilizando o VS Code para treinar e rodar os codigos.

# Aula 4:
nome = "Pedro"
idade = "23"

print("Conhe;o um homem chamado " + nome + ",")
print("ele tem " + idade + "anos")
print("Ele gosta de se chamar " + nome + ",")
print("mas nao gosta de ter" + idade + "anos.")

# Aula 5:
print("Fernanda\nJablonski")
## a.lower = tudo em minusculo
## a.upper = tudo minusculo
## leng(a) = caracteres
## a[0] = mostrar primeiro caracter
## a.index("") = saber em que local esta a letra especifica
## a.replace("", "") = trocar palavras

# Aula 6: Aritmetica Basica
print(3 + 4)
print(10 - 5)
print(3 * 4)
print(10 / 3)
print(10 // 3)  # divisao inteira
print(10 % 3)   # resto da divisao
print(3 ** 2)   # exponenciacao
print(pow(5, 2)) # potencia
print(min(5, 2)) # mostrar o valor menor
from math import
print(floor(3.7)) # arredonda para menos
print(ceil(3.7)) # arredonda para mais
print(round(3.7)) # arredonda para o mais proximo
print(sqrt(36)) # raiz quadrada

# Aula 7: Interagindo com o usuario (input)
nome = input("Qual seu nome? ") 
idade = input("Qual sua idade? ") 
peso = input("Qual seu peso? ") 
print("Oi" + nome + ", sua idade e " + idade)

# Aula 8: Construindo uma calculadora
n1 = float(input())
n2 = float(input())

som = n1 + n2
sub = n1 - n2
vez = n1*n2
div = n1/n2

conta = input()

if conta == soma:
    print(som)
if conta == subtracao:
    print(sub)
if conta == vezes:
    print(vez)
if conta == divisao:
    print(div)
else: 
    print("Nao foi possivel realizar a operacao\nPor favor, tente novamente")

# Aula 9: Listas
frutas = ["Uva", "Abacaxi", "Maca"]
frutas[1] = Laranja # subistitui o item 2 pelo novo nome
frutas2 = frutas.copy
lista_misturada = ["Uva", 45, True]
## variavel.extend(2variavel) = adicionar uma lista dentro da outra

# Aula 10: Tuplas
## imutavel - os valores nao podem ser alterados
coordenadas = (4, 5, 6)

# Aula 11: Funcoes e Indentacao
## codigos que juntamos num mesmo comando
def digaOi():
    print("Oi!")
digaOi() # precisamos chamar a funcao para ela rodar
digaOi("Fernanda")

def diga(nome, idade):
    print("Oi," + nome + ", sua idade e" + str(idade))
diga("Fernanda", "18")

# Aula 12: Instrucao return
def cubo(num):
    return num*num*num
result = cubo(3)
print(result)

# Aula 13: Instrucoes condicionais no python
acordei = True
fome = True

if acordei and fome:
    print("Eu faco meu cafe da manha")
elif acordei != fome:
    print("Acordei, mas estou sem fome")
else:
    print("Estou dormindo")

# Aula 14: Operadores no python
## operadores aritmeticos: +, -, *, /, //, %, **
## operadores de comparacao: ==, !=, <, >, <=, >=
## operadores logicos: and, or, not
## operadores de atribuicao: +=, -=, *=, /=, %=, **=, //=

# Aula 15: Instrucoes condicionais e comparacoes 
def max_num(num1, num2, num3):
    if num1>= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
print(max_num(11, 11.5, 5))

## Aula 16: Calculadora melhorada
# (ja fiz na aula 8)