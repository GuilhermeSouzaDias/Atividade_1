import random


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value  # operador ou operando
        self.left = left
        self.right = right


def print_tree(node, indent='', position='root'):
    if node:
        print(f"{indent}[{position}] - {node.value}")
        indent += '   '
        print_tree(node.left, indent, 'L')
        print_tree(node.right, indent, 'R')

def expressao_para_string(node):
    if node.left is None and node.right is None:
        return str(node.value)
    left = expressao_para_string(node.left)
    right = expressao_para_string(node.right)
    return f"({left} {node.value} {right})"


def criar_expressao_manual():
    # ((7 + 3) * (5 - 2)) / (10 * 20)
    return Node('/',
                Node('*',
                     Node('+', Node('7'), Node('3')),
                     Node('-', Node('5'), Node('2'))
                ),
                Node('*', Node('10'), Node('20'))
           )

def gerar_expressao_aleatoria():
    operadores = ['+', '-', '*', '/']
    operandos = [str(random.randint(1, 20)) for _ in range(4)]
    ops = [random.choice(operadores) for _ in range(3)]

    return Node(ops[2],
                Node(ops[0], Node(operandos[0]), Node(operandos[1])),
                Node(ops[1], Node(operandos[2]), Node(operandos[3]))
           )

def main():
    print("\n=== Árvore de Expressão Manual ===")
    expr1 = criar_expressao_manual()
    print_tree(expr1)
    print("Expressão:", expressao_para_string(expr1))

    print("\n=== Árvore de Expressão Aleatória ===")
    expr2 = gerar_expressao_aleatoria()
    print_tree(expr2)
    print("Expressão:", expressao_para_string(expr2))

main()
