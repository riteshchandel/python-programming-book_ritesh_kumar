PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
RIGHT = {"^"}                                  # right-associative

def to_postfix(tokens):
    out, ops = [], []
    for t in tokens:
        if t.isalnum():
            out.append(t)
        elif t == "(":
            ops.append(t)
        elif t == ")":
            while ops and ops[-1] != "(":
                out.append(ops.pop())
            if not ops:
                raise ValueError("unmatched ')'")
            ops.pop()                          # discard "("
        else:
            while (ops and ops[-1] != "(" and
                   (PREC[ops[-1]] > PREC[t] or
                    (PREC[ops[-1]] == PREC[t] and t not in RIGHT))):
                out.append(ops.pop())
            ops.append(t)
    while ops:
        if ops[-1] == "(":
            raise ValueError("unmatched '('")
        out.append(ops.pop())
    return out

for expr in ["a + b * c", "( a + b ) * c", "a - b - c", "a ^ b ^ c",
             "( 2 + 3 ) * ( 7 - 4 ) / 5"]:
    print(f"{expr:28}-> {' '.join(to_postfix(expr.split()))}")
