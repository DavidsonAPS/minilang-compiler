def parser(tokens):

    i = 0

    while i < len(tokens):

        token_type = tokens[i][0]

        # Ignora quebra de linha
        if token_type == 'NEWLINE':
            i += 1
            continue

        # x = 10
        if token_type == 'ID':

            if i + 2 >= len(tokens):
                return False

            if tokens[i + 1][0] != 'ASSIGN':
                return False

            if tokens[i + 2][0] not in ['NUMBER', 'ID']:
                return False

            i += 3

            # x = 10 + 5
            if i < len(tokens) and tokens[i][0] == 'PLUS':

                if i + 1 >= len(tokens):
                    return False

                if tokens[i + 1][0] not in ['NUMBER', 'ID']:
                    return False

                i += 2

        # print(y)
        elif token_type == 'PRINT':

            estrutura = [
                'PRINT',
                'LPAREN',
                'ID',
                'RPAREN'
            ]

            for item in estrutura:

                if i >= len(tokens):
                    return False

                if tokens[i][0] != item:
                    return False

                i += 1

        else:
            return False

    return True

