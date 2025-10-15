# -*- coding: utf-8 -*-
import random
import string
import time

from livro import Livro


def executar_simulacao_mvp(biblioteca):
    """
    Executa a simulação completa do MVP (Produto Mínimo Viável).
    """
    print("\n" + "=" * 50)
    print("INICIANDO SIMULAÇÃO DO MVP")
    print("=" * 50 + "\n")

    # Limpa o catálogo atual para começar a simulação do zero
    biblioteca._catalogo.firstNode = None
    biblioteca._catalogo.lastNode = None
    biblioteca._catalogo.iterator = None
    biblioteca._catalogo.size = 0

    # --- ETAPA 1: Criar 230 livros (10 para cada letra de A a W) ---
    print("\n--- ETAPA 1: Populando a biblioteca com 230 livros ---")
    letras = string.ascii_uppercase[:23]  # Gera letras de 'A' a 'W'
    for letra in letras:
        for i in range(1, 11):
            titulo = f"Livro {letra}{i}"
            autor = f"Autor {letra}{i}"
            ano = random.randint(1800, 2024)
            editora = f"Editora {string.ascii_uppercase[random.randint(0, 25)]}"
            cidade = "Cidade Exemplo"
            quantidade = random.randint(1, 5)
            biblioteca.adicionar_livro(Livro(titulo, autor, ano, editora, cidade, quantidade))
    print(f"{biblioteca.get_catalogo_iterator().size} livros foram adicionados ao catálogo.")
    time.sleep(2)

    # --- ETAPA 2: Escolher 30 livros e criar uma fila de 10 pessoas em cada ---
    print("\n--- ETAPA 2: Criando filas de espera em 30 livros ---")
    todos_os_livros = biblioteca.get_todos_os_livros()
    random.shuffle(todos_os_livros)  # Embaralha a lista para pegar 30 livros aleatórios
    livros_com_fila = todos_os_livros[:30]

    for livro in livros_com_fila:
        print(f"Processando livro: '{livro.titulo}'")
        # Esgota todos os exemplares do livro
        for i in range(livro.quantidade_total):
            biblioteca.emprestar_livro(livro.titulo, f"UsuárioEmpréstimo_{i + 1}")

        # Adiciona 10 pessoas à fila de reserva
        for i in range(1, 11):
            biblioteca.emprestar_livro(livro.titulo, f"UsuárioReserva_{i}")

    print("\nFilas de espera criadas com sucesso para 30 livros.")
    time.sleep(2)

    # --- ETAPA 3: Simular 20 notificações, empréstimos e devoluções ---
    print("\n--- ETAPA 3: Simulando 20 notificações, empréstimos e devoluções ---")

    livro_a = livros_com_fila[0]
    livro_b = livros_com_fila[1]
    outros_10_livros = livros_com_fila[2:12]

    # Função auxiliar para simular o ciclo completo
    def simular_ciclo(livro, usuario_devolucao):
        print(f"\n> Simulando ciclo para o livro '{livro.titulo}':")
        # 1. Devolução que dispara a notificação
        _, msg_devolucao, notificacao = biblioteca.devolver_livro(livro.titulo, usuario_devolucao)
        print(f"  - {msg_devolucao}")
        time.sleep(1)

        if notificacao:
            print(f"  - {notificacao.replace('\n', '\n    ')}")
            # Extrai o nome do usuário notificado para o próximo passo
            usuario_notificado = notificacao.split("'")[3]
            time.sleep(1)

            # 2. Empréstimo pelo usuário notificado
            print(f"  - Simulando empréstimo por '{usuario_notificado}'...")
            biblioteca.emprestar_livro(livro.titulo, usuario_notificado)
            time.sleep(1)

            # 3. Devolução futura pelo mesmo usuário
            print(f"  - Simulando devolução futura por '{usuario_notificado}'...")
            biblioteca.devolver_livro(livro.titulo, usuario_notificado)
        else:
            print("  - Nenhuma notificação gerada (fila vazia).")

    # Simulação para Livro A (5 vezes)
    print(f"\n-- Sub-etapa: 5 notificações para '{livro_a.titulo}' --")
    for i in range(5):
        simular_ciclo(livro_a, f"AntigoLeitor_A{i + 1}")

    # Simulação para Livro B (5 vezes)
    print(f"\n-- Sub-etapa: 5 notificações para '{livro_b.titulo}' --")
    for i in range(5):
        simular_ciclo(livro_b, f"AntigoLeitor_B{i + 1}")

    # Simulação para outros 10 livros (1 vez cada)
    print("\n-- Sub-etapa: 10 notificações para 10 livros diferentes --")
    for i, livro in enumerate(outros_10_livros):
        simular_ciclo(livro, f"AntigoLeitor_C{i + 1}")

    print("\n" + "=" * 50)
    print("SIMULAÇÃO DO MVP CONCLUÍDA")
    print("=" * 50 + "\n")
