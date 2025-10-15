# -*- coding: utf-8 -*-

# Importa as classes do nosso sistema
from biblioteca import Biblioteca
from livro import Livro


def exibir_menu():
    """
    Exibe o menu principal da interface de usuário.
    """
    print("\n===== Menu da Biblioteca =====")
    print("1. Listar todos os livros")
    print("2. Adicionar um novo livro")
    print("3. Emprestar um livro")
    print("4. Devolver um livro")
    print("5. Ver detalhes de um livro")
    print("0. Sair do sistema")
    print("============================")


def popular_biblioteca(biblioteca):
    """Função para adicionar dados iniciais à biblioteca para teste."""
    print("Populando a biblioteca com dados iniciais...")
    # Adicionando alguns livros
    biblioteca.adicionar_livro(Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, "Allen & Unwin", "Londres", 3))
    biblioteca.adicionar_livro(Livro("1984", "George Orwell", 1949, "Secker & Warburg", "Londres", 5))
    biblioteca.adicionar_livro(Livro("Dom Quixote", "Miguel de Cervantes", 1605, "Francisco de Robles", "Madrid", 2))
    biblioteca.adicionar_livro(Livro("A Arte da Guerra", "Sun Tzu", -500, "Desconhecida", "China", 1))

    # Simulando empréstimos e reservas
    _, msg = biblioteca.emprestar_livro("A Arte da Guerra", "Alice")
    print(msg)
    _, msg = biblioteca.emprestar_livro("A Arte da Guerra", "Bob")  # Vai para a fila
    print(msg)
    _, msg = biblioteca.emprestar_livro("A Arte da Guerra", "Charlie")  # Vai para a fila
    print(msg)

    _, msg = biblioteca.emprestar_livro("1984", "David")
    print(msg)
    print("População inicial concluída.\n")


def listar_livros(biblioteca):
    """
    Exibe todos os livros do catálogo.
    """
    print("\n--- Catálogo de Livros ---")
    catalogo = biblioteca.get_catalogo_iterator()
    if catalogo.size == 0:
        print("O catálogo está vazio.")
        return

    catalogo.first_Node()
    contador = 1
    while not catalogo.isUndefinedIterator():
        livro = catalogo.iterator.data
        print(f"{contador}. {livro}")
        catalogo.nextNode()
        contador += 1
    print("------------------------\n")


def mostrar_detalhes_livro(biblioteca, titulo):
    """
    Mostra informações detalhadas de um livro, incluindo histórico e fila de reserva.
    """
    livro = biblioteca.buscar_livro_por_titulo(titulo)
    if not livro:
        print(f"Erro: Livro '{titulo}' não encontrado.")
        return

    print(f"\n--- Detalhes de '{livro.titulo}' ---")
    print(f"Autor: {livro.autor}")
    print(f"Ano: {livro.ano}")
    print(f"Editora: {livro.editora}, {livro.cidade}")
    print(f"Disponíveis: {livro.quantidade_disponivel}/{livro.quantidade_total}")

    print("\nHistórico de Atividades (mais recente primeiro):")
    if livro.historico.is_empty():
        print("Nenhuma atividade registrada.")
    else:
        print(livro.historico)

    print("\nFila de Reserva (primeiro da fila à esquerda):")
    if livro.fila_reserva.is_empty():
        print("Ninguém na fila.")
    else:
        print(livro.fila_reserva)
    print("---------------------------------------\n")


def main():
    """
    Função principal que executa o loop da interface de usuário.
    """
    biblioteca = Biblioteca()
    print("Sistema de Gerenciamento de Biblioteca inicializado.")

    popular_biblioteca(biblioteca)  # Adiciona dados de exemplo

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            listar_livros(biblioteca)
        elif opcao == '2':
            titulo = input("Digite o título do livro: ")
            autor = input("Digite o autor: ")
            ano = int(input("Digite o ano de publicação: "))
            editora = input("Digite a editora: ")
            cidade = input("Digite a cidade da editora: ")
            qtd = int(input("Digite a quantidade de exemplares: "))
            novo_livro = Livro(titulo, autor, ano, editora, cidade, qtd)
            biblioteca.adicionar_livro(novo_livro)
            print(f"Livro '{titulo}' adicionado ao catálogo.")
        elif opcao == '3':
            titulo = input("Digite o título do livro a emprestar: ")
            usuario = input("Digite o nome do usuário: ")
            _, msg = biblioteca.emprestar_livro(titulo, usuario)
            print(msg)
        elif opcao == '4':
            titulo = input("Digite o título do livro a devolver: ")
            usuario = input("Digite o nome do usuário: ")
            _, msg, notificacao = biblioteca.devolver_livro(titulo, usuario)
            print(msg)
            if notificacao:
                print(notificacao)
        elif opcao == '5':
            titulo = input("Digite o título do livro para ver os detalhes: ")
            mostrar_detalhes_livro(biblioteca, titulo)
        elif opcao == '0':
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

        input("\nPressione Enter para continuar...")


# Ponto de entrada do programa
if __name__ == "__main__":
    main()

