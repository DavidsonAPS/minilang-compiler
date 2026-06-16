# MiniLang Compiler

## Descrição

O MiniLang Compiler é um compilador educacional simplificado desenvolvido para a disciplina de Teoria da Computação.

O projeto implementa as principais etapas de um compilador:

* Análise Léxica
* Análise Sintática
* Análise Semântica
* Geração de Código Intermediário
* Execução do Código

O objetivo é demonstrar, na prática, conceitos fundamentais da Teoria da Computação e da Hierarquia de Chomsky.

---

# Linguagem MiniLang

Exemplo de código:

x = 10
y = x + 5
print(y)

---

# Funcionalidades

* Variáveis
* Números inteiros
* Operador +
* Comando print()
* Verificação de erros sintáticos
* Verificação de erros semânticos
* Geração de pseudo-assembly

---

# Estrutura do Projeto


lexer.py
parser.py
semantic.py
intermediate.py
executor.py
main.py


---

# Etapas do Compilador

## 1. Análise Léxica

Responsável por transformar o código fonte em tokens.

Exemplo:


x = 10 + 5


Saída:


[
 ('ID', 'x'),
 ('ASSIGN', '='),
 ('NUMBER', '10'),
 ('PLUS', '+'),
 ('NUMBER', '5')
]


Conceitos aplicados:

* Autômato Finito Determinístico (AFD)
* Expressões Regulares

---

## 2. Análise Sintática

Responsável por validar a estrutura da linguagem.

Conceitos aplicados:

* Gramática Livre de Contexto (CFL)
* Autômato de Pilha (PDA)

---

## 3. Análise Semântica

Responsável por verificar:

* variáveis declaradas
* uso correto das instruções

Conceitos aplicados:

* Linguagem Sensível ao Contexto (CSL)

---

## 4. Código Intermediário

Exemplo:

LOAD 10
STORE x
LOAD x
ADD 5
STORE y
PRINT y

---

## 5. Execução

Executa as instruções do programa de maneira sequencial.

Conceito aplicado:

* Máquina de Turing

---

# Como Executar

Execute o arquivo principal:

```bash
py main.py
```

---

# Exemplo de Saída

```bash
15
```

---

# Tecnologias Utilizadas

* Python
* Expressões Regulares

---

# Autores

Davidson Augusto Pereira de Sousa - 12824126439
Kaio Brito Alencar Medeiros - 12825211406
João Paulo de Lima Félix- 12824127355
Jardeson Dhyego Borges de Sá - 12824126522
Gabriel Freire Bacelar Huhn - 12823131767