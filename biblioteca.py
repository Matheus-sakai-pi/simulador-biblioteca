import json
lista = []
def carregar():
    global lista
    try:
        with open("livros.json", "r") as arquivo:
            lista = json.load(arquivo)
    except:
        lista = []
def cadastrar():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    titulo_autor = {
        "titulo": titulo,
        "autor": autor
    }
    lista.append(titulo_autor)
    salvar()
def listar():
    for item in lista:
        print("-", item)
def buscar():
    busca = input("Digite o nome do livro: ")
    for item in lista:
        if item["titulo"] == busca:
            print("Livro encontrado")
            print(item)
            return
    print("Livro não encontrado")
def remover():
    removedor = input("Digite o livro que você quer remover: ")
    for item in lista:
        if item["titulo"] == removedor:
            lista.remove(item)
            print("Livro removido")
            salvar()
            return
    print("Arquivo não encontrado")
def salvar():
    with open("livros.json", "w") as arquivo:
        json.dump(lista, arquivo)
def limpar():
    lista.clear()
    salvar()
    print("Biblioteca limpa com sucesso")
carregar()
while True:
    print("[1 - Cadastrar livro]")
    print("[2 - Listar livros]")
    print("[3 - Buscar livro]")
    print("[4 - Remover livro]")
    print("[5 - Sair]")
    print("[6 - Limpar biblioteca]")
    opcao = int(input("Digite aqui: "))
    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        listar()
    elif opcao == 3:
        buscar()
    elif opcao == 4:
        remover()
    elif opcao == 5:
        print("Encerrando...")
        break
    elif opcao == 6:
        limpar()
    else:
        print("Comando Inválido")