# -*- coding: utf-8 -*-

class ListNode:
    """
    Representa um nó em uma lista simplesmente encadeada.

    Atributos:
        data: O dado armazenado no nó.
        nextNode: A referência para o próximo nó na lista.
    """
    def __init__(self, data, nextNode=None):
        """
        Construtor da classe ListNode.
        """
        self.data = data # Armazena o dado do nó.
        self.nextNode = nextNode # Armazena a referência para o próximo nó.

class SinglyLinkedListIterator:
    """
    Representa uma lista simplesmente encadeada com um iterador integrado.
    Esta classe servirá de base para a nossa pilha.
    """
    def __init__(self, firstNode=None):
        self.firstNode = firstNode
        self.lastNode  = firstNode
        self.iterator  = firstNode
        if firstNode:
            self.size = 1
        else:
            self.size = 0

    def insNode(self, data):
        """
        Insere um novo nó com o dado fornecido ANTES da posição atual do iterador.
        O iterador é movido para o nó recém-criado.
        """
        newNode = ListNode(data, None)
        if (self.size == 0): # Trata a lista vazia
            self.iterator = newNode
            self.firstNode = newNode
            self.lastNode = newNode
            self.size += 1
            return True
        elif self.iterator == self.firstNode: # O iterador está no primeiro elemento
            newNode.nextNode = self.firstNode
            self.firstNode = newNode
            self.iterator = newNode
            self.size += 1
            return True
        elif self.iterator: # O iterador está em algum elemento interno
            currentNode = self.firstNode
            while currentNode.nextNode != self.iterator:
                currentNode = currentNode.nextNode
            newNode.nextNode = self.iterator
            currentNode.nextNode = newNode
            self.iterator = newNode
            self.size += 1
            return True
        else:
            # Em uma inserção de pilha, o iterador deve ser sempre o firstNode
            # ou a lista deve estar vazia. Este caso é improvável aqui.
            return False

    def elimNode(self):
        """
        Elimina o nó que está sob o iterador.
        """
        if(self.iterator == self.firstNode): # iterador sobre o primeiro elemento
            if(self.lastNode == self.firstNode): # tem so um Noh
                self.lastNode = None
                self.firstNode = None
                self.iterator = None
                self.size = self.size - 1
                return True
            else: # tem mais de um Node
                self.firstNode = self.iterator.nextNode
                self.iterator.nextNode = None # isola o Noh
                self.iterator = self.firstNode # avanca para o proximo Noh
                self.size = self.size - 1
                return True
        # A eliminação na pilha só ocorrerá no primeiro nó,
        # então outros casos não são necessários para esta implementação.
        return False

    def first_Node(self):
        """
        Coloca o iterador sobre o primeiro nó da lista.
        """
        self.iterator = self.firstNode
        return True

class ArrayStack:
    """
    Implementação de uma pilha (stack) usando uma lista Simplesmente Encadeada como base.
    LIFO (Last-In, First-Out).
    """

    def __init__(self):
        """
        Construtor. Cria e retorna uma pilha vazia.
        """
        self._list = SinglyLinkedListIterator() # A pilha é composta por uma lista encadeada.

    def __len__(self):
        """
        Retorna quantos elementos estão na pilha.

        Retorno:
            int: O número de elementos na pilha.
        """
        return self._list.size # Retorna o tamanho da lista interna.

    def is_empty(self):
        """
        Retorna True se a pilha estiver vazia, False caso contrário.

        Retorno:
            bool: True se a pilha não contém elementos, False caso contrário.
        """
        return self._list.size == 0 # Verifica se o tamanho da lista interna é zero.

    def push(self, e):
        """
        Adiciona o elemento 'e' no topo da pilha.
        Isto é equivalente a inserir no início da lista encadeada.

        Parâmetros:
            e: O elemento a ser adicionado na pilha.
        """
        self._list.first_Node() # Posiciona o iterador no início (mesmo se for None).
        self._list.insNode(e) # Insere o novo elemento antes do iterador (tornando-se o novo firstNode).

    def top(self):
        """
        Retorna o elemento do topo da pilha, mas não o remove.
        Lança uma exceção se a pilha estiver vazia.

        Retorno:
            O elemento no topo da pilha.
        """
        if self.is_empty():
            raise IndexError("A pilha está vazia (top)") # Lança um erro se a pilha estiver vazia.
        return self._list.firstNode.data # O topo da pilha é o primeiro nó da lista.

    def pop(self):
        """
        Remove e retorna o elemento do topo da pilha.
        Lança uma exceção se a pilha estiver vazia.

        Retorno:
            O elemento removido do topo da pilha.
        """
        if self.is_empty():
            raise IndexError("A pilha está vazia (pop)") # Lança um erro se a pilha estiver vazia.
        data_to_return = self._list.firstNode.data # Guarda o dado do topo.
        self._list.first_Node() # Posiciona o iterador no primeiro nó.
        self._list.elimNode() # Remove o primeiro nó.
        return data_to_return # Retorna o dado guardado.

    def __str__(self):
        """
        Retorna uma representação em string da pilha, mostrando o topo.
        """
        if self.is_empty():
            return "Pilha: [ ]"

        result = "Pilha: [ "
        curr = self._list.firstNode
        while curr:
            result += str(curr.data)
            if curr.nextNode:
                result += " <- "
            curr = curr.nextNode
        result += " ] (Topo à esquerda)"
        return result

# Exemplo de uso para demonstrar a funcionalidade da classe.
if __name__ == "__main__":
    # Cria uma nova pilha.
    pilha = ArrayStack()
    print(f"Pilha criada: {pilha}")
    print(f"A pilha está vazia? {pilha.is_empty()}")

    # Adicionando elementos à pilha
    print("\nEmpilhando 10, 20 e 30...")
    pilha.push(10)
    pilha.push(20)
    pilha.push(30)
    print(f"Pilha agora: {pilha}")
    print(f"Tamanho da pilha: {len(pilha)}")
    print(f"A pilha está vazia? {pilha.is_empty()}")

    # Verificando o topo
    print(f"\nElemento no topo: {pilha.top()}")

    # Removendo elementos
    print("\nDesempilhando um elemento...")
    removido = pilha.pop()
    print(f"Elemento removido: {removido}")
    print(f"Pilha agora: {pilha}")
    print(f"Tamanho da pilha: {len(pilha)}")

    print("\nDesempilhando mais um elemento...")
    removido = pilha.pop()
    print(f"Elemento removido: {removido}")
    print(f"Pilha agora: {pilha}")
    print(f"Novo topo: {pilha.top()}")

    print("\nDesempilhando o último elemento...")
    removido = pilha.pop()
    print(f"Elemento removido: {removido}")
    print(f"Pilha agora: {pilha}")
    print(f"A pilha está vazia? {pilha.is_empty()}")

    # Tentando usar pop() em uma pilha vazia (isso irá gerar um erro)
    try:
        print("\nTentando desempilhar de uma pilha vazia...")
        pilha.pop()
    except IndexError as e:
        print(f"Erro esperado capturado: {e}")

