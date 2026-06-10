# RELATÓRIO — COMPILADOR MINILANG

## Disciplina

Teoria da Computação

## Projeto

Desenvolvimento de um compilador simplificado para a linguagem MiniLang

---

# 1. INTRODUÇÃO

O presente trabalho tem como objetivo implementar um compilador educacional simplificado utilizando a linguagem Python.

O projeto foi desenvolvido com foco nos principais conceitos da Teoria da Computação, aplicando na prática elementos da Hierarquia de Chomsky e das etapas fundamentais de compiladores.

A linguagem criada, denominada MiniLang, possui suporte para:

* variáveis
* números inteiros
* operações de soma
* comando print()

Além disso, o compilador implementa:

* análise léxica
* análise sintática
* análise semântica
* geração de código intermediário
* execução do código

Também foi desenvolvida uma interface gráfica utilizando Tkinter para facilitar a interação com o compilador.

---

# 2. OBJETIVOS

## 2.1 Objetivo Geral

Desenvolver um compilador simplificado capaz de interpretar instruções básicas da linguagem MiniLang.

## 2.2 Objetivos Específicos

* Implementar um analisador léxico
* Implementar um analisador sintático
* Implementar um analisador semântico
* Gerar código intermediário
* Executar instruções da linguagem
* Aplicar conceitos da Teoria da Computação

---

# 3. TECNOLOGIAS UTILIZADAS

O projeto foi desenvolvido utilizando:

* Python
* Expressões Regulares (Regex)
* Tkinter

---

# 4. FUNCIONAMENTO DO COMPILADOR

O compilador foi dividido em cinco etapas principais:

```txt id="jlwm122"
Código Fonte
↓
Análise Léxica
↓
Análise Sintática
↓
Análise Semântica
↓
Código Intermediário
↓
Execução
```

---

# 5. ANÁLISE LÉXICA

A análise léxica é responsável por transformar o código fonte em tokens.

Exemplo:

```python id="jlwm123"
x = 10 + 5
```

Saída:

```python id="jlwm124"
[
 ('ID', 'x'),
 ('ASSIGN', '='),
 ('NUMBER', '10'),
 ('PLUS', '+'),
 ('NUMBER', '5')
]
```

O lexer utiliza expressões regulares para reconhecer padrões válidos da linguagem.

Exemplos:

* `\d+` → números
* `[a-zA-Z_]\w*` → variáveis

### Conceitos Aplicados

* Autômato Finito Determinístico (AFD)
* Expressões Regulares

O funcionamento do lexer é semelhante a um AFD, pois os caracteres são lidos sequencialmente até a formação dos tokens.

---

# 6. ANÁLISE SINTÁTICA

A análise sintática verifica se a estrutura do programa está correta.

Exemplo válido:

```python id="jlwm125"
x = 10
```

Exemplo inválido:

```python id="jlwm126"
x + = 10
```

O parser verifica:

* ordem correta dos tokens
* estrutura válida da linguagem

### Conceitos Aplicados

* Gramática Livre de Contexto (CFL)
* Autômato de Pilha (PDA)

A análise sintática funciona de forma semelhante a um PDA, validando a sequência correta das instruções da linguagem.

---

# 7. ANÁLISE SEMÂNTICA

A análise semântica verifica se o código possui significado válido dentro do contexto do programa.

Exemplo inválido:

```python id="jlwm127"
y = x + 5
```

Nesse caso, a variável `x` não foi declarada anteriormente.

A análise semântica verifica:

* existência de variáveis
* uso correto das instruções

### Conceitos Aplicados

* Linguagens Sensíveis ao Contexto (CSL)

O significado das instruções depende do contexto anterior do programa.

---

# 8. GERAÇÃO DE CÓDIGO INTERMEDIÁRIO

Após as validações, o compilador gera um código intermediário semelhante a assembly.

Exemplo:

```assembly id="jlwm128"
LOAD 10
STORE x
LOAD x
ADD 5
STORE y
PRINT y
```

Essa etapa aproxima o funcionamento do projeto de compiladores reais.

---

# 9. EXECUÇÃO

A etapa de execução interpreta as instruções da MiniLang.

Exemplo:

```python id="jlwm129"
x = 10
y = x + 5
print(y)
```

Resultado:

```txt id="jlwm130"
15
```

### Conceito Aplicado

* Máquina de Turing

A execução ocorre de forma sequencial até o término do programa.

---

# 10. INTERFACE GRÁFICA

Foi desenvolvida uma interface gráfica utilizando Tkinter.

A interface permite:

* digitação do código fonte
* compilação do programa
* visualização dos tokens
* visualização dos erros
* visualização do código intermediário
* execução do programa

A interface gráfica tornou o projeto mais intuitivo e interativo.

---

# 11. TESTES REALIZADOS

## 11.1 Código Válido

```python id="jlwm131"
x = 10
y = x + 5
print(y)
```

Resultado:

```txt id="jlwm132"
15
```

---

## 11.2 Erro Sintático

```python id="jlwm133"
x + = 10
```

Resultado:

```txt id="jlwm134"
Erro de sintaxe
```

---

## 11.3 Erro Semântico

```python id="jlwm135"
y = x + 5
```

Resultado:

```txt id="jlwm136"
Erro semântico: variável "x" não definida
```

---

# 12. CONCLUSÃO

O projeto permitiu aplicar, na prática, conceitos fundamentais da Teoria da Computação e do funcionamento de compiladores.

Foi possível compreender:

* análise léxica
* análise sintática
* análise semântica
* geração de código intermediário
* execução de programas

Além disso, o desenvolvimento da interface gráfica tornou o compilador mais interativo e próximo de aplicações reais.

O trabalho contribuiu significativamente para o entendimento dos conceitos da Hierarquia de Chomsky e das etapas presentes em compiladores modernos.

---

# 13. REFERÊNCIAS

* AHO, Alfred V. Compilers: Principles, Techniques and Tools.
* HOPCROFT, John E. Introduction to Automata Theory, Languages and Computation.
* Documentação oficial do Python.
* Material da disciplina de Teoria da Computação.
