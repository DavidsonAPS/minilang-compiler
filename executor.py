def execute(code_lines):

    variables = {}

    for line in code_lines:

        line = line.strip()

        # ignora linha vazia
        if line == "":
            continue

        # print(y)
        if line.startswith('print'):

            var = line[6:-1]

            print(variables[var])

        else:

            left, right = line.split('=')

            left = left.strip()
            right = right.strip()

            # soma
            if '+' in right:

                a, b = right.split('+')

                a = a.strip()
                b = b.strip()

                # pega valor de a
                if a.isdigit():
                    val_a = int(a)
                else:
                    val_a = variables[a]

                # pega valor de b
                if b.isdigit():
                    val_b = int(b)
                else:
                    val_b = variables[b]

                variables[left] = val_a + val_b

            else:

                # número
                if right.isdigit():

                    variables[left] = int(right)

                # variável
                else:

                    variables[left] = variables[right]

