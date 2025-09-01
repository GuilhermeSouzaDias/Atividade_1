class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value  # operador ou operando
        self.left = left
        self.right = right

# Corrigido: função fora da classe
def print_tree(node, indent='', position='root'):
    if node:
        print(f"{indent}[{position}] - {node.value}")
        indent += '   '
        print_tree(node.left, indent, 'L')
        print_tree(node.right, indent, 'R')

def criar_expressao1():
    # ((7 + 3) * (5 - 2)) / (10 * 20)
    return Node('/',
                Node('*',
                     Node('+', Node('7'), Node('3')),
                     Node('-', Node('5'), Node('2'))
                ),
                Node('*', Node('10'), Node('20'))
           )

def main():
    print("=== Árvore de Expressão Matemática (Manual) ===\n")

    expressao = criar_expressao1()

    print("Árvore construída:")
    print_tree(expressao)

    main()
