# -*- coding: utf-8 -*-

class ListNode:
    """
    Classe que representa um Nó em uma lista duplamente encadeada.
    Cada nó armazena um dado (data), uma referência para o próximo nó (nextNode)
    e uma referência para o nó anterior (antNode).
    """

    def __init__(self, data, nextNode=None, antNode=None):
        """
        Construtor da classe ListNode.
        Parâmetros:
            data: O dado a ser armazenado no nó.
            nextNode: A referência para o próximo nó na lista.
            antNode: A referência para o nó anterior na lista.
        """
        self.data = data
        self.nextNode = nextNode
        self.antNode = antNode


class DoublyLinkedListIterator:
    """
    Classe que implementa uma lista duplamente encadeada com um iterador.
    """

    def __init__(self, firstNode=None):
        """
        Construtor da lista.
        Parâmetros:
            firstNode: Opcional, o primeiro nó da lista.
        """
        self.firstNode = firstNode
        self.lastNode = firstNode
        self.iterator = firstNode
        if firstNode:
            self.size = 1
        else:
            self.size = 0

    def addNode(self, data):
        """
        Anexa um novo nó com o 'data' fornecido DEPOIS do iterador.
        O iterador é movido para o nó recém-criado.

        Parâmetros:
            data: O dado para o novo nó.
        Retorno:
            True se a operação for bem-sucedida, False caso contrário.
        """
        newNode = ListNode(data, None, None)

        if self.size == 0:
            self.iterator = newNode
            self.firstNode = newNode
            self.lastNode = newNode
            self.size += 1
            return True
        elif self.iterator == self.lastNode:
            newNode.antNode = self.lastNode
            self.lastNode.nextNode = newNode
            self.iterator = newNode
            self.lastNode = newNode
            self.size += 1
            return True
        elif self.iterator:
            newNode.nextNode = self.iterator.nextNode
            newNode.antNode = self.iterator
            if self.iterator.nextNode:
                self.iterator.nextNode.antNode = newNode
            self.iterator.nextNode = newNode
            self.iterator = newNode
            self.size += 1
            return True
        else:
            print("Iterador indefinido. Para usar o método, o iterador deve estar definido.")
            return False

    def insNode(self, data):
        """
        Insere um novo nó com o 'data' fornecido ANTES do iterador.
        O iterador é movido para o nó recém-criado.

        Parâmetros:
            data: O dado para o novo nó.
        Retorno:
            True se a operação for bem-sucedida, False caso contrário.
        """
        newNode = ListNode(data, None, None)

        if self.size == 0:
            self.iterator = newNode
            self.firstNode = newNode
            self.lastNode = newNode
            self.size += 1
            return True
        elif self.iterator == self.firstNode:
            newNode.nextNode = self.firstNode
            self.firstNode.antNode = newNode
            self.firstNode = newNode
            self.iterator = newNode
            self.size += 1
            return True
        elif self.iterator:
            prev = self.iterator.antNode
            newNode.nextNode = self.iterator
            newNode.antNode = prev
            prev.nextNode = newNode
            self.iterator.antNode = newNode
            self.iterator = newNode
            self.size += 1
            return True
        else:
            print("Iterador indefinido. Para usar o método, o iterador deve estar definido.")
            return False

    def elimNode(self):
        """
        Elimina o nó que está sob o iterador.
        O iterador avança para o próximo nó (se houver).

        Retorno:
            True se a operação for bem-sucedida, False caso contrário.
        """
        if not self.iterator:
            print("Iterador indefinido. Impossível eliminar.")
            return False

        if self.size == 1:
            self.firstNode = None
            self.lastNode = None
            self.iterator = None
            self.size = 0
            return True

        if self.iterator == self.firstNode:
            self.firstNode = self.iterator.nextNode
            self.firstNode.antNode = None
            self.iterator = self.firstNode
            self.size -= 1
            return True

        if self.iterator == self.lastNode:
            self.lastNode = self.iterator.antNode
            self.lastNode.nextNode = None
            self.iterator = None
            self.size -= 1
            return True

        prev = self.iterator.antNode
        nex = self.iterator.nextNode
        prev.nextNode = nex
        nex.antNode = prev
        self.iterator = nex
        self.size -= 1
        return True

    def first_Node(self):
        """Coloca o iterador sobre o primeiro nó da lista."""
        self.iterator = self.firstNode
        return True

    def last_Node(self):
        """Coloca o iterador sobre o último nó da lista."""
        self.iterator = self.lastNode
        return True

    def nextNode(self):
        """Avança o iterador para o próximo nó."""
        if self.iterator:
            self.iterator = self.iterator.nextNode
        return True

    def antNode(self):
        """Retrocede o iterador para o nó anterior."""
        if self.iterator:
            self.iterator = self.iterator.antNode
        return True

    def posNode(self, position):
        """
        Posiciona o iterador em um nó específico baseado na posição (1-based).
        Se a posição for inválida, o iterador fica indefinido.

        Parâmetros:
            position (int): A posição desejada (de 1 até o tamanho da lista).
        """
        if 1 <= position <= self.size:
            i = 1
            self.iterator = self.firstNode
            while i < position:
                self.iterator = self.iterator.nextNode
                i += 1
        else:
            self.iterator = None

    def isUndefinedIterator(self):
        """
        Verifica se o iterador está indefinido (None).
        Retorno:
            True se o iterador for None, False caso contrário.
        """
        return self.iterator is None

