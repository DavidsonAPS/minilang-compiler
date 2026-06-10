def generate_code(tokens):

    code = []

    i = 0

    while i < len(tokens):

        token_type = tokens[i][0]

        # ignora quebra de linha
        if token_type == 'NEWLINE':
            i += 1
            continue

        # atribuição
        if token_type == 'ID':

            var = tokens[i][1]

            value = tokens[i + 2][1]

            code.append(f'LOAD {value}')

            # soma
            if i + 4 < len(tokens):

                if tokens[i + 3][0] == 'PLUS':

                    value2 = tokens[i + 4][1]

                    code.append(f'ADD {value2}')

            code.append(f'STORE {var}')

        # print
        elif token_type == 'PRINT':

            var = tokens[i + 2][1]

            code.append(f'PRINT {var}')

        i += 1

    return code

