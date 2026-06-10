from lexer import lexer
from parser import parser
from semantic import semantic
from intermediate import generate_code
from executor import execute

def compilar(code):

    print("=" * 50)
    print("COMPILADOR MINILANG")
    print("=" * 50)

    print("\nCÓDIGO FONTE:")
    print(code)

    # LÉXICO
    print("\n[1] ANÁLISE LÉXICA")

    tokens = lexer(code)

    for token in tokens:
        print(token)

    # SINTÁTICO
    print("\n[2] ANÁLISE SINTÁTICA")

    if parser(tokens):
        print("Sintaxe válida!")
    else:
        print("Erro de sintaxe!")
        return

    # SEMÂNTICO
    print("\n[3] ANÁLISE SEMÂNTICA")

    try:
        semantic(tokens)
        print("Semântica válida!")

    except Exception as erro:
        print(erro)
        return

    # CÓDIGO INTERMEDIÁRIO
    print("\n[4] CÓDIGO INTERMEDIÁRIO")

    codigo_intermediario = generate_code(tokens)

    for linha in codigo_intermediario:
        print(linha)

    # EXECUÇÃO
    print("\n[5] EXECUÇÃO")

    execute(code.strip().split('\n'))

    print("\nCOMPILAÇÃO FINALIZADA")


# código de teste
code = """
x = 10
y = x + 5
print(y)
"""

compilar(code)

