# Sistema de cadastro de alunos com menu interativo

alunos = {}

def cadastrarAluno(nome, idade, notas=[0,0,0]):
    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": notas
    }
    alunos[len(alunos)] = aluno

def listarAlunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    for chave, valor in alunos.items():
        print(f"{chave}: {valor}")

def removerAluno(nome):
    idx = encontrarAluno(nome)
    if idx == -1:
        print(f"Aluno '{nome}' não encontrado.")
        return
    del alunos[idx]
    print(f"Aluno '{nome}' removido com sucesso.")

def encontrarAluno(nome):
    for chave, valor in alunos.items():
        if valor["nome"] == nome:
            return chave
    return -1

def acrescentarNotas(notas, nome):
    idx = encontrarAluno(nome)
    if idx == -1:
        print(f"Aluno '{nome}' não encontrado.")
        return
    alunos[idx]["notas"] = notas
    print(f"Notas de '{nome}' atualizadas.")

def calcularMedia(nome):
    idx = encontrarAluno(nome)
    if idx == -1:
        print(f"Aluno '{nome}' não encontrado.")
        return
    media = sum(alunos[idx]["notas"]) / 3
    print(f"Média de '{nome}': {round(media, 1)}")

def menu():
    while True:
        print("\n--- Sistema de Cadastro de Alunos ---")
        print("1. Cadastrar aluno")
        print("2. Listar alunos")
        print("3. Remover aluno")
        print("4. Acrescentar notas")
        print("5. Calcular média de um aluno")
        print("6. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            nome = input("Nome: ")
            idade = int(input("Idade: "))
            cadastrarAluno(nome, idade)
        elif escolha == '2':
            listarAlunos()
        elif escolha == '3':
            nome = input("Nome do aluno a remover: ")
            removerAluno(nome)
        elif escolha == '4':
            nome = input("Nome do aluno: ")
            notas_input = input("Novas notas (separadas por espaço): ")
            notas = list(map(int, notas_input.split()))
            if notas[0] < 0 or notas[0] > 10 or notas[1] < 0 or notas[1] > 10 or notas[2] < 0 or notas[2] > 10:
                print("Entradas Inválidas!")
            else:
                acrescentarNotas(notas, nome)
        elif escolha == '5':
            nome = input("Nome do aluno: ")
            calcularMedia(nome)
        elif escolha == '6':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()