print("hello world") # Escreve Hello World no terminal

# Soma de dois valores
num1 = 10 # tipo int
num2 = 2.5 # tipo float (flutuante)
nome = "Joelson Dias" # tipo str (string = texto)
possuiCNH = False # tipo bool (booleano) = verdadeiro ou falso
 
print(type(nome))

# Perguntr o nome do cliente e mostrar mensagem de boas vindas
cliente = input("informe seu nome:")
print(f"Olá, {cliente} seja bem-vindo!")

# Perguntar o valor do item e quantidade e mostrar resultado
valorItem = float(input("informe o valor do produto: "))
quantidade = int(input("Quantos itens são?: "))

print(f"O valor total é {valorItem * quantidade}")