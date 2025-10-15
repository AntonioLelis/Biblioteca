# -*- coding: utf-8 -*-

class ArrayQueue:
    """
    Implementação de uma fila (queue) usando um array circular como base.
    FIFO (First-In, First-Out).
    """
    DEFAULT_CAPACITY = 10  # Define uma capacidade inicial para a fila

    def __init__(self):
        """
        Construtor. Cria e retorna uma fila vazia.
        """
        # CORREÇÃO: Alterado de ArrayQueue2 para ArrayQueue
        self._data = [None] * ArrayQueue.DEFAULT_CAPACITY
        self._size = 0
        self._first = 0  # Aponta para o índice do primeiro elemento

    def __len__(self):
        """Retorna o número de elementos na fila."""
        return self._size

    def is_empty(self):
        """Retorna True se a fila estiver vazia."""
        return self._size == 0

    def first(self):
        """
        Retorna (sem remover) o primeiro elemento da fila.
        Lança uma exceção se a fila estiver vazia.
        """
        if self.is_empty():
            raise IndexError('A fila está vazia (first)')
        return self._data[self._first]

    def dequeue(self):
        """
        Remove e retorna o primeiro elemento da fila.
        Lança uma exceção se a fila estiver vazia.
        """
        if self.is_empty():
            raise IndexError('A fila está vazia (dequeue)')

        answer = self._data[self._first]
        self._data[self._first] = None  # Ajuda o garbage collector
        self._first = (self._first + 1) % len(self._data)
        self._size -= 1
        return answer

    def enqueue(self, e):
        """Adiciona um elemento ao final da fila."""
        if self._size == len(self._data):
            self._resize(2 * len(self._data))  # Dobra o tamanho do array se estiver cheio

        avail = (self._first + self._size) % len(self._data)
        self._data[avail] = e
        self._size += 1

    def _resize(self, cap):
        """Redimensiona o array para uma nova capacidade."""
        old = self._data
        self._data = [None] * cap
        walk = self._first
        for k in range(self._size):
            self._data[k] = old[walk]
            walk = (1 + walk) % len(old)
        self._first = 0

    def __str__(self):
        """Retorna uma representação em string da fila."""
        if self.is_empty():
            return "Fila: [ ]"

        result = "Fila: [ "
        walk = self._first
        itens = []
        for _ in range(self._size):
            itens.append(str(self._data[walk]))
            walk = (walk + 1) % len(self._data)

        result += ", ".join(itens)
        result += " ] (Frente à esquerda)"
        return result

