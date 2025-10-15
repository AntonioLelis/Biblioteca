# -*- coding: utf-8 -*-

# Importa as classes de Pilha e Fila dos arquivos que já criamos.
from pilha import ArrayStack
from fila import ArrayQueue


class Livro:
    """
    Classe que representa um livro na biblioteca.

    Esta classe encapsula todas as informações de um livro, incluindo seus dados
    básicos, a pilha de histórico de empréstimos e a fila de reservas.
    """

    def __init__(self, titulo, autor, ano, editora, cidade, quantidade):
        """
        Construtor da classe Livro.

        Parâmetros:
            titulo (str): O título do livro.
            autor (str): O autor do livro.
            ano (int): O ano de publicação.
            editora (str): A editora do livro.
            cidade (str): A cidade de publicação.
            quantidade (int): A quantidade de exemplares disponíveis.
        """
        # --- Dados do Livro ---
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.editora = editora
        self.cidade = cidade

        # --- Controle de Empréstimo ---
        self.quantidade_total = quantidade
        self.quantidade_disponivel = quantidade

        # --- Estruturas de Dados Associadas ---
        # Cada livro terá sua própria pilha para o histórico.
        self.historico = ArrayStack()

        # Cada livro terá sua própria fila para as reservas.
        self.fila_reserva = ArrayQueue()

    def __str__(self):
        """
        Retorna uma representação em string do objeto Livro.
        Facilita a impressão dos detalhes do livro.
        """
        return (f'"{self.titulo}" por {self.autor} ({self.ano}) - '
                f'Disponíveis: {self.quantidade_disponivel}/{self.quantidade_total}')

    def emprestar(self):
        """
        Tenta realizar o empréstimo de um exemplar.
        Retorna True se bem-sucedido, False caso contrário.
        """
        if self.quantidade_disponivel > 0:
            self.quantidade_disponivel -= 1
            return True
        return False

    def devolver(self):
        """
        Realiza a devolução de um exemplar.
        """
        if self.quantidade_disponivel < self.quantidade_total:
            self.quantidade_disponivel += 1
            return True
        return False  # Não pode devolver mais livros do que o total
