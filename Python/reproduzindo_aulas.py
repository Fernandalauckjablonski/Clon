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
elif conta == subtracao:
    print(sub)
elif conta == vezes:
    print(vez)
elif conta == divisao:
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

# Aula 16: Calculadora aprimorada
## (ja fiz na aula 8)

# Aula 17: Dicionarios em python
## estruturas de dados com referencias
meses = {
    1: "Janeiro",
    2: "Fevereiro", 
    3: "Marco",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro"
}

print(meses[3])
print(meses.get(15, "Chave nao encontrada"))

# Aula 18: Loops while
## executa um bloco de codigo enquanto uma condicao for verdadeira
i = 1
while i <= 5:
    print(i)
    i += 1

print("Fim do loop")

# exemplo com input do usuario
resposta = ""
while resposta != "sair":
    resposta = input("Digite 'sair' para terminar: ")
    if resposta != "sair":
        print("Voce digitou:", resposta)

print("Programa encerrado!")

# Aula 19: Jogo usando while
palavra_secreta = "python"
palavra_adivinhada = ["_"] * len(palavra_secreta)
tentativas = 6
letras_tentadas = []

print("Bem-vindo ao jogo da forca!")
print("Palavra:", " ".join(palavra_adivinhada))

while tentativas > 0 and "_" in palavra_adivinhada:
    print(f"\nTentativas restantes: {tentativas}")
    print("Letras já tentadas:", ", ".join(letras_tentadas))
    
    letra = input("Digite uma letra: ").lower()
    
    if letra in letras_tentadas:
        print("Você já tentou essa letra!")
        continue
    
    letras_tentadas.append(letra)
    
    if letra in palavra_secreta:
        print("Acertou!")
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == letra:
                palavra_adivinhada[i] = letra
    else:
        print("Errou!")
        tentativas -= 1
    
    print("Palavra:", " ".join(palavra_adivinhada))

if "_" not in palavra_adivinhada:
    print("\nParabéns! Você ganhou!")
else:
    print(f"\nVocê perdeu! A palavra era: {palavra_secreta}")

# Aula 20 e 21: Loops for
## executa um bloco de codigo para cada item em uma sequencia
frutas = ["maca", "banana", "laranja", "uva"]

for fruta in frutas:
    print(fruta)

# loop for com range
for i in range(5):
    print(i)

# loop for com range personalizado
for i in range(2, 8):
    print(i)

# loop for com range e step
for i in range(0, 10, 2):
    print(i)

# loop for com strings
nome = "Python"
for letra in nome:
    print(letra)

# loop for com dicionarios
pessoa = {"nome": "Ana", "idade": 25, "cidade": "São Paulo"}
for chave in pessoa:
    print(f"{chave}: {pessoa[chave]}")

# usando items() para pegar chave e valor
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

# Aula 22: Funcao expoente
def expoente(base, exp):
    resultado = 1
    for i in range(exp):
        resultado *= base
    return resultado

print(expoente(2, 3))  # 2^3 = 8
print(expoente(5, 2))  # 5^2 = 25

# exemplo com loop for aninhado
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")

# Aula 23: Criptografador em python
def criptografar(mensagem, chave):
    resultado = ""
    for char in mensagem:
        if char.isalpha():
            # Determina se é maiúscula ou minúscula
            if char.isupper():
                # Para maiúsculas (A-Z)
                resultado += chr((ord(char) - ord('A') + chave) % 26 + ord('A'))
            else:
                # Para minúsculas (a-z)
                resultado += chr((ord(char) - ord('a') + chave) % 26 + ord('a'))
        else:
            # Mantém caracteres que não são letras
            resultado += char
    return resultado

def descriptografar(mensagem, chave):
    return criptografar(mensagem, -chave)

# Exemplo de uso
mensagem_original = "Hello World!"
chave_secreta = 3

mensagem_criptografada = criptografar(mensagem_original, chave_secreta)
print(f"Mensagem original: {mensagem_original}")
print(f"Mensagem criptografada: {mensagem_criptografada}")

mensagem_descriptografada = descriptografar(mensagem_criptografada, chave_secreta)
print(f"Mensagem descriptografada: {mensagem_descriptografada}")

# Programa interativo
while True:
    opcao = input("\nEscolha uma opção:\n1 - Criptografar\n2 - Descriptografar\n3 - Sair\nOpção: ")
    
    if opcao == "1":
        texto = input("Digite o texto para criptografar: ")
        chave = int(input("Digite a chave (número): "))
        resultado = criptografar(texto, chave)
        print(f"Texto criptografado: {resultado}")
    
    elif opcao == "2":
        texto = input("Digite o texto para descriptografar: ")
        chave = int(input("Digite a chave (número): "))
        resultado = descriptografar(texto, chave)
        print(f"Texto descriptografado: {resultado}")
    
    elif opcao == "3":
        print("Programa encerrado!")
        break
    
    else:
        print("Opção inválida! Tente novamente.")

# Aula 24: Listas bidimensionais em python 
## estruturas de dados que armazenam dados em linhas e colunas
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Acessando elementos da matriz
print(matriz[0][1])  # elemento da linha 0, coluna 1 = 2
print(matriz[2][0])  # elemento da linha 2, coluna 0 = 7

# Percorrendo uma matriz com loops aninhados
print("Matriz completa:")
for linha in matriz:
    for elemento in linha:
        print(elemento, end=" ")
    print()  # quebra de linha após cada linha da matriz

# Exemplo prático: notas de alunos
notas_alunos = [
    ["Ana", 8.5, 9.0, 7.5],
    ["Bruno", 7.0, 8.0, 9.5],
    ["Carlos", 9.0, 8.5, 8.0]
]

print("\nNotas dos alunos:")
for aluno in notas_alunos:
    nome = aluno[0]
    nota1 = aluno[1]
    nota2 = aluno[2]
    nota3 = aluno[3]
    media = (nota1 + nota2 + nota3) / 3
    print(f"{nome}: {nota1}, {nota2}, {nota3} - Média: {media:.2f}")

# Criando uma matriz vazia e preenchendo
linhas = 3
colunas = 4
matriz_vazia = []

for i in range(linhas):
    linha = []
    for j in range(colunas):
        linha.append(0)
    matriz_vazia.append(linha)

print("\nMatriz 3x4 preenchida com zeros:")
for linha in matriz_vazia:
    print(linha)

# Aula 25: Comentarios em python 
## comentarios sao textos que nao sao executados pelo interpretador
## servem para explicar o codigo e tornar mais legivel
## em python usamos # para comentarios de uma linha
## para comentarios de multiplas linhas podemos usar """ ou '''

# Este é um comentário de uma linha

"""
Este é um comentário
de múltiplas linhas
usando aspas triplas
"""

'''
Este também é um comentário
de múltiplas linhas
usando aspas simples triplas
'''

# Comentários são úteis para:
# 1. Explicar código complexo
# 2. Documentar funções e classes
# 3. Deixar notas para outros programadores
# 4. Temporariamente desabilitar código

def calcular_media(notas):
    """
    Função que calcula a média de uma lista de notas
    
    Args:
        notas (list): Lista com as notas do aluno
    
    Returns:
        float: Média das notas
    """
    # Verifica se a lista não está vazia
    if len(notas) == 0:
        return 0
    
    # Calcula a soma das notas
    soma = sum(notas)
    
    # Retorna a média
    return soma / len(notas)

# Exemplo de uso da função
notas_aluno = [8.5, 9.0, 7.5, 8.0]
media = calcular_media(notas_aluno)
print(f"Média do aluno: {media}")

# Comentários também podem ser usados para desabilitar código temporariamente
# print("Esta linha não será executada")

# Aula 26: Try e Except em python
## tratamento de erros e excecoes
## permite que o programa continue executando mesmo quando ocorre um erro

# Exemplo básico de try/except
try:
    numero = int(input("Digite um número: "))
    resultado = 10 / numero
    print(f"10 dividido por {numero} é {resultado}")
except ValueError:
    print("Erro: Você deve digitar um número válido!")
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero!")

# Try/except com else e finally
try:
    idade = int(input("Digite sua idade: "))
except ValueError:
    print("Idade inválida!")
else:
    # Executa apenas se não houver erro
    print(f"Sua idade é {idade} anos")
finally:
    # Sempre executa, independente de erro ou não
    print("Fim da verificação de idade")

# Exemplo prático: lendo um arquivo
def ler_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, 'r') as arquivo:
            conteudo = arquivo.read()
            return conteudo
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado!")
        return None
    except PermissionError:
        print(f"Erro: Sem permissão para ler o arquivo '{nome_arquivo}'!")
        return None

# Função para validar entrada do usuário
def obter_numero_valido():
    while True:
        try:
            numero = float(input("Digite um número: "))
            return numero
        except ValueError:
            print("Entrada inválida! Digite apenas números.")

# Exemplo de uso
print("Calculadora segura:")
try:
    num1 = obter_numero_valido()
    operacao = input("Digite a operação (+, -, *, /): ")
    num2 = obter_numero_valido()
    
    if operacao == "+":
        resultado = num1 + num2
    elif operacao == "-":
        resultado = num1 - num2
    elif operacao == "*":
        resultado = num1 * num2
    elif operacao == "/":
        if num2 == 0:
            raise ZeroDivisionError("Divisão por zero não é permitida!")
        resultado = num1 / num2
    else:
        raise ValueError("Operação inválida!")
    
    print(f"Resultado: {num1} {operacao} {num2} = {resultado}")

except ZeroDivisionError as e:
    print(f"Erro matemático: {e}")
except ValueError as e:
    print(f"Erro de valor: {e}")
except Exception as e:
    print(f"Erro inesperado: {e}")

# Aula 27-30: Manipulando arquivos 
## permite ler, escrever e manipular arquivos no sistema
# r = leitura
# w = escrita (sobrescreve o arquivo)
# a = anexar (adiciona ao final do arquivo)
# x = criação exclusiva (falha se o arquivo já existir)

# Escrevendo em um arquivo
def escrever_arquivo(nome_arquivo, conteudo):
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            arquivo.write(conteudo)
        print(f"Arquivo '{nome_arquivo}' criado com sucesso!")
    except Exception as e:
        print(f"Erro ao escrever arquivo: {e}")

# Lendo um arquivo
def ler_arquivo_completo(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()
            return conteudo
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado!")
        return None
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        return None

# Adicionando conteúdo a um arquivo existente
def adicionar_ao_arquivo(nome_arquivo, conteudo):
    try:
        with open(nome_arquivo, 'a', encoding='utf-8') as arquivo:
            arquivo.write(conteudo)
        print(f"Conteúdo adicionado ao arquivo '{nome_arquivo}'!")
    except Exception as e:
        print(f"Erro ao adicionar conteúdo: {e}")

# Lendo arquivo linha por linha
def ler_linhas(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()
            return linhas
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado!")
        return []
    except Exception as e:
        print(f"Erro ao ler linhas: {e}")
        return []

# Exemplo prático: sistema de notas
def salvar_notas(nome_aluno, notas):
    nome_arquivo = f"notas_{nome_aluno.lower().replace(' ', '_')}.txt"
    conteudo = f"Aluno: {nome_aluno}\n"
    conteudo += f"Notas: {', '.join(map(str, notas))}\n"
    conteudo += f"Média: {sum(notas)/len(notas):.2f}\n"
    conteudo += f"Data: {__import__('datetime').datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
    
    escrever_arquivo(nome_arquivo, conteudo)
    return nome_arquivo

def carregar_notas(nome_arquivo):
    linhas = ler_linhas(nome_arquivo)
    if linhas:
        print("Conteúdo do arquivo:")
        for linha in linhas:
            print(linha.strip())

# Exemplo de uso
print("\n=== Sistema de Manipulação de Arquivos ===")

# Criando um arquivo de exemplo
texto_exemplo = """Este é um exemplo de arquivo de texto.
Podemos escrever múltiplas linhas.
Python torna fácil trabalhar com arquivos!"""

escrever_arquivo("exemplo.txt", texto_exemplo)

# Lendo o arquivo criado
print("\nConteúdo do arquivo:")
conteudo = ler_arquivo_completo("exemplo.txt")
if conteudo:
    print(conteudo)

# Adicionando mais conteúdo
adicionar_ao_arquivo("exemplo.txt", "\n\nEsta linha foi adicionada depois!")

# Lendo novamente
print("\nConteúdo após adição:")
linhas = ler_linhas("exemplo.txt")
for i, linha in enumerate(linhas, 1):
    print(f"Linha {i}: {linha.strip()}")

# Exemplo com notas de aluno
nome_estudante = "Maria Silva"
notas_estudante = [8.5, 9.0, 7.5, 8.8]
arquivo_criado = salvar_notas(nome_estudante, notas_estudante)

print(f"\nArquivo de notas criado: {arquivo_criado}")
carregar_notas(arquivo_criado)
