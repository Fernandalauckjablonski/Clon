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

# Aula 31-32: Modulos ## permitem organizar e reutilizar codigo
## dividir programas grandes em arquivos menores e mais gerenciaveis

# Importando modulos built-in do Python
import math
import random
import datetime
import os

# Usando funcoes do modulo math
print("\n=== Modulo Math ===")
print(f"Raiz quadrada de 16: {math.sqrt(16)}")
print(f"Pi: {math.pi}")
print(f"Seno de 90 graus: {math.sin(math.radians(90))}")
print(f"Logaritmo de 10: {math.log10(10)}")

# Usando funcoes do modulo random
print("\n=== Modulo Random ===")
print(f"Numero aleatorio entre 1 e 10: {random.randint(1, 10)}")
print(f"Numero aleatorio float: {random.random()}")

cores = ["vermelho", "azul", "verde", "amarelo"]
print(f"Cor aleatoria: {random.choice(cores)}")

numeros = [1, 2, 3, 4, 5]
random.shuffle(numeros)
print(f"Lista embaralhada: {numeros}")

# Usando modulo datetime
print("\n=== Modulo Datetime ===")
agora = datetime.datetime.now()
print(f"Data e hora atual: {agora}")
print(f"Apenas a data: {agora.date()}")
print(f"Apenas a hora: {agora.time()}")
print(f"Formatado: {agora.strftime('%d/%m/%Y %H:%M:%S')}")

# Calculando diferenca de datas
nascimento = datetime.date(1990, 5, 15)
hoje = datetime.date.today()
idade = hoje - nascimento
print(f"Dias vividos: {idade.days}")

# Usando modulo os
print("\n=== Modulo OS ===")
print(f"Diretorio atual: {os.getcwd()}")
print(f"Sistema operacional: {os.name}")

# Listando arquivos no diretorio atual
try:
    arquivos = os.listdir('.')
    print("Arquivos no diretorio atual:")
    for arquivo in arquivos[:5]:  # mostra apenas os primeiros 5
        print(f"  - {arquivo}")
except Exception as e:
    print(f"Erro ao listar arquivos: {e}")

# Importando funcoes especificas
from math import sqrt, pi, sin, cos
from random import randint, choice

print(f"\nUsando imports especificos:")
print(f"Raiz de 25: {sqrt(25)}")
print(f"Numero aleatorio: {randint(1, 100)}")

# Criando alias para modulos
import datetime as dt
import random as rd

print(f"Data com alias: {dt.date.today()}")
print(f"Random com alias: {rd.choice(['A', 'B', 'C'])}")

# Exemplo pratico: gerador de senhas
def gerar_senha(tamanho=8):
    import string
    caracteres = string.ascii_letters + string.digits + "!@#$%"
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

print(f"\nSenha gerada: {gerar_senha(12)}")

# Exemplo pratico: calculadora cientifica
def calculadora_cientifica():
    print("\n=== Calculadora Cientifica ===")
    print("1. Raiz quadrada")
    print("2. Potencia")
    print("3. Logaritmo")
    print("4. Seno")
    print("5. Cosseno")
    
    try:
        opcao = int(input("Escolha uma opcao: "))
        numero = float(input("Digite um numero: "))
        
        if opcao == 1:
            resultado = math.sqrt(numero)
            print(f"Raiz quadrada de {numero}: {resultado}")
        elif opcao == 2:
            expoente = float(input("Digite o expoente: "))
            resultado = math.pow(numero, expoente)
            print(f"{numero} elevado a {expoente}: {resultado}")
        elif opcao == 3:
            resultado = math.log10(numero)
            print(f"Log10 de {numero}: {resultado}")
        elif opcao == 4:
            resultado = math.sin(math.radians(numero))
            print(f"Seno de {numero} graus: {resultado}")
        elif opcao == 5:
            resultado = math.cos(math.radians(numero))
            print(f"Cosseno de {numero} graus: {resultado}")
        else:
            print("Opcao invalida!")
    except ValueError:
        print("Entrada invalida!")
    except Exception as e:
        print(f"Erro: {e}")

# Executar calculadora
calculadora_cientifica()

# Exemplo: sistema de backup de arquivos
def fazer_backup():
    import shutil
    import os
    
    try:
        # Criar pasta de backup se nao existir
        if not os.path.exists('backup'):
            os.makedirs('backup')
        
        # Nome do backup com timestamp
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        nome_backup = f"backup/backup_{timestamp}.txt"
        
        # Copiar arquivo de exemplo se existir
        if os.path.exists('exemplo.txt'):
            shutil.copy2('exemplo.txt', nome_backup)
            print(f"Backup criado: {nome_backup}")
        else:
            print("Arquivo exemplo.txt nao encontrado para backup")
    
    except Exception as e:
        print(f"Erro ao fazer backup: {e}")

fazer_backup()

# Gerenciador Pip
## permite instalar, atualizar e remover pacotes Python
## pip install nome_do_pacote - instala um pacote
## pip uninstall nome_do_pacote - remove um pacote
## pip list - lista pacotes instalados
## pip show nome_do_pacote - mostra informacoes sobre um pacote
## pip freeze - lista pacotes com versoes (util para requirements.txt)
## pip install -r requirements.txt - instala pacotes de um arquivo

print("\n=== Gerenciador Pip ===")
print("Comandos uteis do pip:")
print("pip install pacote - instala um pacote")
print("pip uninstall pacote - remove um pacote")
print("pip list - lista pacotes instalados")
print("pip show pacote - informacoes do pacote")
print("pip freeze - lista com versoes")
print("pip install -r requirements.txt - instala de arquivo")

# Exemplo de como verificar se um pacote esta instalado
def verificar_pacote(nome_pacote):
    try:
        __import__(nome_pacote)
        print(f"Pacote '{nome_pacote}' esta instalado")
        return True
    except ImportError:
        print(f"Pacote '{nome_pacote}' NAO esta instalado")
        return False

# Verificando alguns pacotes comuns
pacotes_comuns = ['requests', 'numpy', 'pandas', 'matplotlib']
for pacote in pacotes_comuns:
    verificar_pacote(pacote)

# Exemplo de requirements.txt
requirements_exemplo = """
requests==2.25.1
numpy==1.21.0
pandas==1.3.0
matplotlib==3.4.2
flask==1.1.1
"""

print(f"\nExemplo de requirements.txt:")
print(requirements_exemplo)

# Simulando instalacao de pacote (apenas demonstrativo)
def simular_instalacao(pacote):
    print(f"Simulando: pip install {pacote}")
    print(f"Collecting {pacote}...")
    print(f"Installing collected packages: {pacote}")
    print(f"Successfully installed {pacote}")

simular_instalacao("requests")


# Aula 33: Classes e objetos em python 
## programacao orientada a objetos (POO)
## permite criar objetos que contem dados (atributos) e funcoes (metodos)

# Definindo uma classe simples
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def apresentar(self):
        print(f"Oi, eu sou {self.nome} e tenho {self.idade} anos")
    
    def fazer_aniversario(self):
        self.idade += 1
        print(f"Parabens! Agora {self.nome} tem {self.idade} anos")

# Criando objetos (instancias) da classe
pessoa1 = Pessoa("Ana", 25)
pessoa2 = Pessoa("Carlos", 30)

# Usando metodos dos objetos
pessoa1.apresentar()
pessoa2.apresentar()

pessoa1.fazer_aniversario()

# Exemplo mais complexo: classe Conta Bancaria
class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        self.historico = []
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.historico.append(f"Deposito: +R${valor:.2f}")
            print(f"Deposito de R${valor:.2f} realizado. Saldo atual: R${self.saldo:.2f}")
        else:
            print("Valor de deposito deve ser positivo!")
    
    def sacar(self, valor):
        if valor > 0:
            if valor <= self.saldo:
                self.saldo -= valor
                self.historico.append(f"Saque: -R${valor:.2f}")
                print(f"Saque de R${valor:.2f} realizado. Saldo atual: R${self.saldo:.2f}")
            else:
                print("Saldo insuficiente!")
        else:
            print("Valor de saque deve ser positivo!")
    
    def consultar_saldo(self):
        print(f"Saldo atual de {self.titular}: R${self.saldo:.2f}")
        return self.saldo
    
    def extrato(self):
        print(f"\n=== Extrato de {self.titular} ===")
        if self.historico:
            for transacao in self.historico:
                print(transacao)
        else:
            print("Nenhuma transacao realizada")
        print(f"Saldo atual: R${self.saldo:.2f}")

# Exemplo de uso da classe ContaBancaria
conta1 = ContaBancaria("Maria Silva", 1000)
conta2 = ContaBancaria("Joao Santos")

conta1.consultar_saldo()
conta1.depositar(500)
conta1.sacar(200)
conta1.extrato()

conta2.depositar(300)
conta2.sacar(50)
conta2.extrato()

# Exemplo: classe Carro
class Carro:
    def __init__(self, marca, modelo, ano, cor):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.velocidade = 0
        self.ligado = False
    
    def ligar(self):
        if not self.ligado:
            self.ligado = True
            print(f"{self.marca} {self.modelo} foi ligado!")
        else:
            print("O carro ja esta ligado!")
    
    def desligar(self):
        if self.ligado and self.velocidade == 0:
            self.ligado = False
            print(f"{self.marca} {self.modelo} foi desligado!")
        elif self.velocidade > 0:
            print("Nao e possivel desligar o carro em movimento!")
        else:
            print("O carro ja esta desligado!")
    
    def acelerar(self, incremento):
        if self.ligado:
            self.velocidade += incremento
            print(f"Acelerando... Velocidade atual: {self.velocidade} km/h")
        else:
            print("Ligue o carro primeiro!")
    
    def frear(self, decremento):
        if self.ligado:
            self.velocidade = max(0, self.velocidade - decremento)
            print(f"Freando... Velocidade atual: {self.velocidade} km/h")
        else:
            print("O carro esta desligado!")
    
    def info(self):
        status = "ligado" if self.ligado else "desligado"
        print(f"{self.marca} {self.modelo} ({self.ano}) - Cor: {self.cor}")
        print(f"Status: {status}, Velocidade: {self.velocidade} km/h")

# Testando a classe Carro
meu_carro = Carro("Toyota", "Corolla", 2020, "Prata")
meu_carro.info()
meu_carro.ligar()
meu_carro.acelerar(30)
meu_carro.acelerar(20)
meu_carro.frear(15)
meu_carro.frear(35)
meu_carro.desligar()
meu_carro.info()

# Aula 34: Sets
## estruturas de dados que armazenam elementos unicos (sem duplicatas)
## sao mutaveis mas nao permitem elementos repetidos
## lista.append = adicionar ao final da lista
## del lista [:] = limpar itens da lista
## lista.count("") = diz quantas vezes algum item especifico aparece
## lista.clear[] = limpar itens da lista


# Criando sets
frutas_set = {"maca", "banana", "laranja", "uva"}
numeros_set = {1, 2, 3, 4, 5}
set_vazio = set()

print("=== Sets em Python ===")
print(f"Set de frutas: {frutas_set}")
print(f"Set de numeros: {numeros_set}")

# Adicionando elementos
frutas_set.add("manga")
print(f"Apos adicionar manga: {frutas_set}")

# Tentando adicionar elemento duplicado (nao tera efeito)
frutas_set.add("maca")
print(f"Tentando adicionar maca novamente: {frutas_set}")

# Removendo elementos
frutas_set.remove("banana")  # remove() gera erro se elemento nao existir
print(f"Apos remover banana: {frutas_set}")

frutas_set.discard("kiwi")  # discard() nao gera erro se elemento nao existir
print(f"Tentando remover kiwi (nao existe): {frutas_set}")

# Operacoes com sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Uniao (elementos que estao em qualquer um dos sets)
uniao = set1.union(set2)
print(f"\nUniao de {set1} e {set2}: {uniao}")

# Intersecao (elementos que estao em ambos os sets)
intersecao = set1.intersection(set2)
print(f"Intersecao: {intersecao}")

# Diferenca (elementos que estao no primeiro mas nao no segundo)
diferenca = set1.difference(set2)
print(f"Diferenca (set1 - set2): {diferenca}")

# Diferenca simetrica (elementos que estao em um ou outro, mas nao em ambos)
diff_simetrica = set1.symmetric_difference(set2)
print(f"Diferenca simetrica: {diff_simetrica}")

# Verificando se um elemento esta no set
print(f"\n3 esta em set1? {3 in set1}")
print(f"10 esta em set1? {10 in set1}")

# Convertendo lista com duplicatas em set (remove duplicatas)
lista_com_duplicatas = [1, 2, 2, 3, 3, 3, 4, 5, 5]
set_sem_duplicatas = set(lista_com_duplicatas)
print(f"\nLista original: {lista_com_duplicatas}")
print(f"Set sem duplicatas: {set_sem_duplicatas}")

# Exemplo pratico: sistema de tags
class SistemaTags:
    def __init__(self):
        self.tags_disponiveis = {"python", "programacao", "web", "dados", "ia", "mobile"}
        self.tags_usuario = set()
    
    def adicionar_tag(self, tag):
        tag = tag.lower()
        if tag in self.tags_disponiveis:
            self.tags_usuario.add(tag)
            print(f"Tag '{tag}' adicionada!")
        else:
            print(f"Tag '{tag}' nao esta disponivel")
    
    def remover_tag(self, tag):
        tag = tag.lower()
        self.tags_usuario.discard(tag)
        print(f"Tag '{tag}' removida!")
    
    def mostrar_tags(self):
        print(f"Suas tags: {self.tags_usuario}")
    
    def sugerir_tags(self):
        sugestoes = self.tags_disponiveis - self.tags_usuario
        print(f"Tags sugeridas: {sugestoes}")

# Testando sistema de tags
sistema = SistemaTags()
sistema.adicionar_tag("python")
sistema.adicionar_tag("web")
sistema.adicionar_tag("java")  # nao disponivel
sistema.mostrar_tags()
sistema.sugerir_tags()
sistema.remover_tag("python")
sistema.mostrar_tags()

# Aula 35: Collections Counter
from collections import Counter

# Counter é uma subclasse de dict para contar objetos hashable
print("\n=== Collections Counter ===")

# Contando caracteres em uma string
texto = "python programming"
contador_chars = Counter(texto)
print(f"Caracteres em '{texto}': {contador_chars}")

# Contando palavras em uma lista
palavras = ["python", "java", "python", "javascript", "python", "java"]
contador_palavras = Counter(palavras)
print(f"Palavras: {contador_palavras}")

# Contando elementos mais comuns
print(f"3 palavras mais comuns: {contador_palavras.most_common(3)}")

# Contando números
numeros = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
contador_nums = Counter(numeros)
print(f"Numeros: {contador_nums}")

# Operações com Counter
contador1 = Counter(['a', 'b', 'c', 'a', 'b', 'b'])
contador2 = Counter(['a', 'b', 'b', 'd', 'd'])

print(f"\nContador 1: {contador1}")
print(f"Contador 2: {contador2}")

# Soma de contadores
soma = contador1 + contador2
print(f"Soma: {soma}")

# Subtração de contadores
subtracao = contador1 - contador2
print(f"Subtração: {subtracao}")

# Intersecção (valores mínimos)
intersecao = contador1 & contador2
print(f"Intersecção: {intersecao}")

# União (valores máximos)
uniao = contador1 | contador2
print(f"União: {uniao}")

# Exemplo prático: análise de texto
def analisar_texto(texto):
    # Remove pontuação e converte para minúsculas
    import string
    texto_limpo = texto.translate(str.maketrans('', '', string.punctuation)).lower()
    palavras = texto_limpo.split()
    
    contador = Counter(palavras)
    
    print(f"\nAnálise do texto:")
    print(f"Total de palavras: {sum(contador.values())}")
    print(f"Palavras únicas: {len(contador)}")
    print(f"Palavras mais comuns:")
    
    for palavra, freq in contador.most_common(5):
        print(f"  {palavra}: {freq}")

# Testando análise de texto
texto_exemplo = "Python é uma linguagem de programação. Python é fácil de aprender. Programação em Python é divertida."
analisar_texto(texto_exemplo)

# Exemplo: sistema de votação
class SistemaVotacao:
    def __init__(self):
        self.votos = Counter()
    
    def votar(self, candidato):
        self.votos[candidato] += 1
        print(f"Voto registrado para {candidato}")
    
    def resultado(self):
        print("\n=== Resultado da Votação ===")
        total_votos = sum(self.votos.values())
        print(f"Total de votos: {total_votos}")
        
        for candidato, votos in self.votos.most_common():
            percentual = (votos / total_votos) * 100 if total_votos > 0 else 0
            print(f"{candidato}: {votos} votos ({percentual:.1f}%)")
    
    def vencedor(self):
        if self.votos:
            vencedor = self.votos.most_common(1)[0]
            return vencedor[0]
        return None

# Testando sistema de votação
votacao = SistemaVotacao()
votacao.votar("Ana")
votacao.votar("Bruno")
votacao.votar("Ana")
votacao.votar("Carlos")
votacao.votar("Ana")
votacao.votar("Bruno")

votacao.resultado()
print(f"Vencedor: {votacao.vencedor()}")

# Aula 36 e 37: Collections NamedTruple
from collections import namedtuple

# NamedTuple é uma subclasse de tuple que permite acesso aos elementos por nome
print("\n=== Collections NamedTuple ===")

# Criando um NamedTuple
Pessoa = namedtuple('Pessoa', ['nome', 'idade', 'cidade'])

# Criando instâncias
pessoa1 = Pessoa('Ana', 25, 'São Paulo')
pessoa2 = Pessoa('Bruno', 30, 'Rio de Janeiro')

print(f"Pessoa 1: {pessoa1}")
print(f"Nome: {pessoa1.nome}, Idade: {pessoa1.idade}, Cidade: {pessoa1.cidade}")

# Acessando por índice (como tuple normal)
print(f"Primeiro elemento: {pessoa1[0]}")

# NamedTuple é imutável
try:
    pessoa1.nome = "Maria"  # Isso gerará erro
except AttributeError as e:
    print(f"Erro: {e}")

# Exemplo prático: coordenadas
Ponto = namedtuple('Ponto', ['x', 'y'])

ponto1 = Ponto(10, 20)
ponto2 = Ponto(30, 40)

def calcular_distancia(p1, p2):
    import math
    return math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)

distancia = calcular_distancia(ponto1, ponto2)
print(f"\nDistância entre {ponto1} e {ponto2}: {distancia:.2f}")

# Exemplo: dados de funcionário
Funcionario = namedtuple('Funcionario', ['nome', 'cargo', 'salario', 'departamento'])

funcionarios = [
    Funcionario('Roberta', 'Desenvolvedora', 8000, 'TI'),
    Funcionario('Bob', 'Analista', 6000, 'TI'),
    Funcionario('Carol', 'Gerente', 12000, 'Vendas'),
    Funcionario('David', 'Designer', 7000, 'Marketing')
]

print("\n=== Lista de Funcionários ===")
for func in funcionarios:
    print(f"{func.nome} - {func.cargo} - R${func.salario} - {func.departamento}")

# Filtrando funcionários por departamento
funcionarios_ti = [f for f in funcionarios if f.departamento == 'TI']
print(f"\nFuncionários de TI: {len(funcionarios_ti)}")

# Calculando média salarial
media_salarial = sum(f.salario for f in funcionarios) / len(funcionarios)
print(f"Média salarial: R${media_salarial:.2f}")

# Método _replace para criar nova instância com valores alterados
funcionario_promovido = funcionarios[0]._replace(cargo='Desenvolvedora Senior', salario=10000)
print(f"\nPromoção: {funcionario_promovido}")

# Convertendo para dicionário
dict_funcionario = funcionarios[0]._asdict()
print(f"Como dicionário: {dict_funcionario}")

# Exemplo: sistema de produtos
Produto = namedtuple('Produto', ['codigo', 'nome', 'preco', 'categoria', 'estoque'])

produtos = [
    Produto('P001', 'Notebook', 2500.00, 'Eletrônicos', 10),
    Produto('P002', 'Mouse', 50.00, 'Eletrônicos', 100),
    Produto('P003', 'Livro Python', 80.00, 'Livros', 25),
    Produto('P004', 'Cadeira', 300.00, 'Móveis', 15)
]

def buscar_produto(codigo):
    for produto in produtos:
        if produto.codigo == codigo:
            return produto
    return None

def produtos_por_categoria(categoria):
    return [p for p in produtos if p.categoria == categoria]

def valor_total_estoque():
    return sum(p.preco * p.estoque for p in produtos)

# Testando sistema de produtos
produto_encontrado = buscar_produto('P001')
if produto_encontrado:
    print(f"\nProduto encontrado: {produto_encontrado.nome} - R${produto_encontrado.preco}")

eletronicos = produtos_por_categoria('Eletrônicos')
print(f"Eletrônicos em estoque: {len(eletronicos)}")

valor_total = valor_total_estoque()
print(f"Valor total do estoque: R${valor_total:.2f}")
