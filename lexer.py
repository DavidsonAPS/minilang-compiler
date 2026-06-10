import re

TOKENS = [
    ('NUMBER', r'\d+'),
    ('PRINT', r'print'),
    ('ID', r'[a-zA-Z_]\w*'),
    ('ASSIGN', r'='),
    ('PLUS', r'\+'),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('NEWLINE', r'\n'),
    ('SKIP', r'[ \t]+'),
]

def lexer(code):

    tokens = []

    regex = '|'.join(
        f'(?P<{name}>{pattern})'
        for name, pattern in TOKENS
    )

    for match in re.finditer(regex, code):

        kind = match.lastgroup
        value = match.group()

        if kind == 'SKIP':
            continue

        tokens.append((kind, value))

    return tokens

