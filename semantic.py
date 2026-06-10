def semantic(tokens):

    variables = set()

    i = 0

    while i < len(tokens):

        token_type = tokens[i][0]

        # ignora quebra de linha
        if token_type == 'NEWLINE':
            i += 1
            continue

        # atribuição
        if token_type == 'ID':

            var_name = tokens[i][1]

            # lado direito da atribuição
            if i + 2 < len(tokens):

                right = tokens[i + 2]

                # se usar variável
                if right[0] == 'ID':

                    if right[1] not in variables:

                        raise Exception(
                            f'Erro semântico: variável "{right[1]}" não definida'
                        )

            variables.add(var_name)

        # print
        elif token_type == 'PRINT':

            var_token = tokens[i + 2]

            if var_token[1] not in variables:

                raise Exception(
                    f'Erro semântico: variável "{var_token[1]}" não definida'
                )

        i += 1

