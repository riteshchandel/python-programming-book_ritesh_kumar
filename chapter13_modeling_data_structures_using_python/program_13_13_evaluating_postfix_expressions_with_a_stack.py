import operator

OPS = {"+": operator.add, "-": operator.sub,
       "*": operator.mul, "/": operator.truediv}

def evaluate(postfix):
    stack = []
    for t in postfix.split():
        if t in OPS:
            if len(stack) < 2:
                raise ValueError(f"operator {t!r} lacks operands")
            right, left = stack.pop(), stack.pop()   # order matters
            stack.append(OPS[t](left, right))
        else:
            stack.append(float(t))
    if len(stack) != 1:
        raise ValueError(f"{len(stack)} values left on the stack")
    return stack[0]

for p in ["2 3 + 7 4 - * 5 /", "100 20 - 4 /", "5 +", "1 2 3 +",
          "8 0 /"]:
    try:
        print(f"{p:20} = {evaluate(p)}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"{p:20} -> {type(e).__name__}: {e}")
