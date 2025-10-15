# -*- coding: utf-8 -*-
from datetime import datetime

# Importa as classes das nossas estruturas de dados e modelos
from lista_duplamente_encadeada import DoublyLinkedListIterator


# A classe Livro será usada como tipo, mas não precisa ser instanciada aqui.

class Biblioteca:
    """
    Classe principal que gerencia o catálogo de livros e as operações da biblioteca.
    Contém toda a lógica de negócio, sem se preocupar com a interface do usuário.
    """

    def __init__(self):
        """
        Construtor. Inicializa a biblioteca com um catálogo vazio.
        O catálogo é a nossa lista duplamente encadeada.
        """
        self._catalogo = DoublyLinkedListIterator()

    def adicionar_livro(self, livro_obj):
        """
        Adiciona um novo objeto Livro ao catálogo da biblioteca.

        Parâmetros:
            livro_obj (Livro): O objeto do tipo Livro a ser adicionado.
        """
        # Para adicionar, posicionamos o iterador no último nó e usamos addNode.
        self._catalogo.last_Node()
        self._catalogo.addNode(livro_obj)
        # A responsabilidade de imprimir mensagens foi movida para a interface (main.py)
        return True

    def buscar_livro_por_titulo(self, titulo):
        """
        Busca um livro no catálogo pelo título.
        A busca não é sensível a maiúsculas/minúsculas.

        Parâmetros:
            titulo (str): O título do livro a ser buscado.

        Retorno:
            O objeto Livro se encontrado, caso contrário retorna None.
        """
        if self._catalogo.size == 0:
            return None

        self._catalogo.first_Node()  # Começa a busca do primeiro nó.
        while not self._catalogo.isUndefinedIterator():
            livro_atual = self._catalogo.iterator.data
            if livro_atual.titulo.lower() == titulo.lower():
                return livro_atual  # Retorna o objeto livro encontrado
            self._catalogo.nextNode()
        return None  # Retorna None se o loop terminar e não encontrar o livro.

    def emprestar_livro(self, titulo, usuario):
        """
        Gerencia o processo de empréstimo de um livro.
        Retorna uma tupla (status_boolean, mensagem_string).
        """
        livro = self.buscar_livro_por_titulo(titulo)
        if not livro:
            return False, f"Erro: Livro '{titulo}' não encontrado no catálogo."

        if livro.emprestar():
            timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            registro = f"Empréstimo para '{usuario}' em {timestamp}"
            livro.historico.push(registro)
            return True, f"Empréstimo realizado com sucesso para '{usuario}'."
        else:
            livro.fila_reserva.enqueue(usuario)
            return False, f"Não há exemplares de '{titulo}' disponíveis. '{usuario}' foi adicionado à fila de reserva."

    def devolver_livro(self, titulo, usuario):
        """
        Gerencia o processo de devolução de um livro.
        Retorna uma tupla (status_boolean, mensagem_string, notificacao_string).
        """
        livro = self.buscar_livro_por_titulo(titulo)
        if not livro:
            return False, f"Erro: Livro '{titulo}' não encontrado no catálogo.", None

        if livro.devolver():
            timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            registro = f"Devolução por '{usuario}' em {timestamp}"
            livro.historico.push(registro)

            notificacao = None
            if not livro.fila_reserva.is_empty():
                proximo_usuario = livro.fila_reserva.dequeue()
                notificacao = (f"\n--- NOTIFICAÇÃO ---\n"
                               f"O livro '{titulo}' está disponível!\n"
                               f"Notificando o próximo da fila: '{proximo_usuario}'.\n"
                               f"'{proximo_usuario}' tem 24h para retirar o livro.\n"
                               f"-------------------")

            return True, f"Devolução de '{titulo}' por '{usuario}' registrada com sucesso.", notificacao
        else:
            return False, f"Erro: Não foi possível registrar a devolução de '{titulo}'. A quantidade já está no máximo.", None

    def get_catalogo_iterator(self):
        """
        Retorna o iterador do catálogo para ser usado externamente (ex: na listagem).
        """
        return self._catalogo

