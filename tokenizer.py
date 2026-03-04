IFF_TOKEN = "<->"
IMPLIES_TOKEN = "->"
AND_TOKEN = '^'
OR_TOKEN = 'v'
NOT_TOKEN = '~'
OPEN_PARENTHESIS_TOKEN = '('
CLOSE_PARENTHESIS_TOKEN = ')'

def replace_equivalence(expression: str) -> str:
    expression = expression.replace('<=>',  IFF_TOKEN)
    expression = expression.replace('=>',   IMPLIES_TOKEN)
    expression = expression.replace('[',    OPEN_PARENTHESIS_TOKEN)
    expression = expression.replace(']',    CLOSE_PARENTHESIS_TOKEN)
    # Special chars here
    expression = expression.replace('↔',    IFF_TOKEN)
    expression = expression.replace('⟷',   IFF_TOKEN)
    expression = expression.replace('→',    IMPLIES_TOKEN)
    expression = expression.replace('⇒',   IMPLIES_TOKEN)
    expression = expression.replace('∨',    OR_TOKEN)
    expression = expression.replace('¬',    NOT_TOKEN)
    return expression

def tokenize(expression: str) -> list[str]:
    tokens: list[str] = []

    head = 0
    # "(a^b)=>b"
    while head < len(expression):
        if expression[head] == IFF_TOKEN[0]:
            pass

    return tokens