KEYWORDS = {"int", "float", "char"}

OPERATORS_2 = {
    "==", "!=", "<=", ">=",
    "&&", "||", "++", "--"
}

OPERATORS_1 = {
    "+", "-", "*", "/", "%",
    "=", "<", ">", "!",
    "&", "|", "^"
}

DELIMITERS = {
    ";", ",", "(", ")", "{", "}"
}


def lexical_analyzer(filename):
    with open(filename, "r") as file:
        text = file.read()

    i = 0
    token_no = 1

    print("-" * 50)
    print(f"{'TOKEN#':<8} {'LEXEME':<15} {'TOKEN TYPE'}")
    print("-" * 50)

    while i < len(text):

        ch = text[i]

        # Skip whitespace
        if ch.isspace():
            i += 1
            continue

        # Keywords and Identifiers
        elif ch.isalpha() or ch == '_':
            start = i

            while (
                i < len(text)
                and (text[i].isalnum() or text[i] == '_')
            ):
                i += 1

            lexeme = text[start:i]

            if lexeme in KEYWORDS:
                token = "KEYWORD"
            else:
                token = "IDENTIFIER"

            print(f"{token_no:<8} {lexeme:<15} {token}")
            token_no += 1

        # Numbers
        elif ch.isdigit():
            start = i

            while i < len(text) and text[i].isdigit():
                i += 1

            lexeme = text[start:i]
            token = "NUMBER"

            print(f"{token_no:<8} {lexeme:<15} {token}")
            token_no += 1

        # Operators
        elif ch in "+-*/%=<>!&|^":

            if (
                i + 1 < len(text)
                and text[i:i + 2] in OPERATORS_2
            ):
                lexeme = text[i:i + 2]
                i += 2
            else:
                lexeme = ch
                i += 1

            token = "OPERATOR"

            print(f"{token_no:<8} {lexeme:<15} {token}")
            token_no += 1

        # Delimiters
        elif ch in DELIMITERS:

            lexeme = ch
            token = "DELIMITER"

            print(f"{token_no:<8} {lexeme:<15} {token}")

            i += 1
            token_no += 1

        # Ignore unknown characters
        else:
            i += 1

    print("-" * 50)


# Run the analyzer
lexical_analyzer("File.txt")