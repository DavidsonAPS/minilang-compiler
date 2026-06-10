import tkinter as tk
from tkinter import scrolledtext

from lexer import lexer
from parser import parser
from semantic import semantic
from intermediate import generate_code


def compilar():

    output_area.delete('1.0', tk.END)

    code = code_area.get('1.0', tk.END)

    output_area.insert(tk.END, "=====================================\n")
    output_area.insert(tk.END, "         MINILANG COMPILER\n")
    output_area.insert(tk.END, "=====================================\n\n")

    # LÉXICO
    output_area.insert(tk.END, "[1] ANÁLISE LÉXICA\n\n")

    tokens = lexer(code)

    for token in tokens:
        output_area.insert(tk.END, f"{token}\n")

    # SINTÁTICO
    output_area.insert(tk.END, "\n[2] ANÁLISE SINTÁTICA\n\n")

    if parser(tokens):
        output_area.insert(tk.END, "✓ Sintaxe válida!\n")
    else:
        output_area.insert(tk.END, "✗ Erro de sintaxe!\n")
        return

    # SEMÂNTICO
    output_area.insert(tk.END, "\n[3] ANÁLISE SEMÂNTICA\n\n")

    try:
        semantic(tokens)
        output_area.insert(tk.END, "✓ Semântica válida!\n")

    except Exception as erro:
        output_area.insert(tk.END, f"✗ {erro}\n")
        return

    # INTERMEDIÁRIO
    output_area.insert(tk.END, "\n[4] CÓDIGO INTERMEDIÁRIO\n\n")

    codigo_intermediario = generate_code(tokens)

    for linha in codigo_intermediario:
        output_area.insert(tk.END, f"{linha}\n")

    # EXECUÇÃO
    output_area.insert(tk.END, "\n[5] EXECUÇÃO\n\n")

    variables = {}

    for line in code.strip().split('\n'):

        line = line.strip()

        if line == "":
            continue

        if line.startswith('print'):

            var = line[6:-1]

            output_area.insert(
                tk.END,
                f"➜ {variables[var]}\n"
            )

        else:

            left, right = line.split('=')

            left = left.strip()
            right = right.strip()

            if '+' in right:

                a, b = right.split('+')

                a = a.strip()
                b = b.strip()

                val_a = variables[a] if not a.isdigit() else int(a)
                val_b = variables[b] if not b.isdigit() else int(b)

                variables[left] = val_a + val_b

            else:

                if right.isdigit():
                    variables[left] = int(right)
                else:
                    variables[left] = variables[right]

    output_area.insert(tk.END, "\n✓ COMPILAÇÃO FINALIZADA\n")


# JANELA
window = tk.Tk()

window.title("MiniLang Compiler")
window.geometry("1000x750")
window.configure(bg="#1e1e1e")

# TÍTULO
title = tk.Label(
    window,
    text="MiniLang Compiler",
    font=("Segoe UI", 24, "bold"),
    bg="#1e1e1e",
    fg="#00ff88"
)

title.pack(pady=15)

# SUBTÍTULO
subtitle = tk.Label(
    window,
    text="Compilador Educacional Simplificado",
    font=("Segoe UI", 11),
    bg="#1e1e1e",
    fg="white"
)

subtitle.pack()

# LABEL CÓDIGO
code_label = tk.Label(
    window,
    text="Código Fonte",
    font=("Segoe UI", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)

code_label.pack(pady=(20, 5))

# ÁREA DE CÓDIGO
code_area = scrolledtext.ScrolledText(
    window,
    width=90,
    height=12,
    font=("Consolas", 13),
    bg="#252526",
    fg="#ffffff",
    insertbackground="white",
    bd=0
)

code_area.pack(pady=10)

# CÓDIGO INICIAL
code_area.insert(
    tk.END,
    "x = 10\ny = x + 5\nprint(y)"
)

# BOTÃO
compile_button = tk.Button(
    window,
    text="COMPILAR",
    font=("Segoe UI", 13, "bold"),
    bg="#00ff88",
    fg="black",
    activebackground="#00cc6a",
    padx=20,
    pady=10,
    bd=0,
    cursor="hand2",
    command=compilar
)

compile_button.pack(pady=15)

# LABEL SAÍDA
output_label = tk.Label(
    window,
    text="Saída do Compilador",
    font=("Segoe UI", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)

output_label.pack(pady=(10, 5))

# ÁREA DE SAÍDA
output_area = scrolledtext.ScrolledText(
    window,
    width=100,
    height=18,
    font=("Consolas", 11),
    bg="#252526",
    fg="#00ff88",
    insertbackground="white",
    bd=0
)

output_area.pack(pady=10)

window.mainloop()

