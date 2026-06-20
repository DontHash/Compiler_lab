def remove_left_recursion(grammar):
    """
    grammar: dict where key = non-terminal, value = list of productions
    Example:
    {
        "E": ["E+T", "T"],
        "T": ["T*F", "F"],
        "F": ["(E)", "id"]
    }
    """
    new_grammar = {}

    for non_terminal, productions in grammar.items():
        alpha = []  # left-recursive parts
        beta = []   # non-left-recursive parts

        for prod in productions:
            if prod.startswith(non_terminal):
                # left recursion: A -> Aα
                alpha.append(prod[len(non_terminal):])
            else:
                beta.append(prod)

        if alpha:
            # create new non-terminal
            new_non_terminal = non_terminal + "'"
            new_grammar[non_terminal] = [b + new_non_terminal for b in beta]
            new_grammar[new_non_terminal] = [a + new_non_terminal for a in alpha] + ["ε"]
        else:
            new_grammar[non_terminal] = productions

    return new_grammar


# Example usage
grammar = {
    "E": ["E+T", "T"],
    "T": ["T*F", "F"],
    "F": ["(E)", "id"]
}

new_grammar = remove_left_recursion(grammar)

print("Transformed Grammar:")
for nt, prods in new_grammar.items():
    print(f"{nt} -> {' | '.join(prods)}")
