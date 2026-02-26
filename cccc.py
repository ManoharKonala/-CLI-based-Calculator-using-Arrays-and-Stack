import math

# ---------- Tokenizer ----------
def tokenize(expr):
    """Turn expression string into a list (array) of tokens: numbers, operators, parens."""
    token_array = []
    i = 0
    n = len(expr)
    while i < n:
        ch = expr[i]
        if ch.isspace():
            i += 1
            continue
        if ch.isdigit() or ch == '.':
            num_chars = [ch]
            i += 1
            while i < n and (expr[i].isdigit() or expr[i] == '.'):
                num_chars.append(expr[i]); i += 1
            token_array.append(''.join(num_chars))
            continue
        # multi-char operators could be added here
        if ch in '+-*/^()':
            token_array.append(ch)
            i += 1
            continue
        raise ValueError(f"Unexpected character: {ch}")
    return token_array  # this is an array (list) of tokens

# ---------- Shunting-yard to RPN ----------
prec = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
right_assoc = {'^'}

def infix_to_rpn(token_array):
    """Convert token array to RPN (postfix) array using shunting-yard algorithm."""
    rpn_output_array = []            # array for output tokens (RPN)
    operator_stack = []               # operator stack
    for t in token_array:
        if is_number(t):
            rpn_output_array.append(t)
        elif t in prec:
            while operator_stack and operator_stack[-1] in prec:
                top = operator_stack[-1]
                if (top in right_assoc and prec[top] > prec[t]) or (top not in right_assoc and prec[top] >= prec[t]):
                    rpn_output_array.append(operator_stack.pop())
                else:
                    break
            operator_stack.append(t)
        elif t == '(':
            operator_stack.append(t)
        elif t == ')':
            while operator_stack and operator_stack[-1] != '(':
                rpn_output_array.append(operator_stack.pop())
            if not operator_stack or operator_stack[-1] != '(':
                raise ValueError("Mismatched parentheses")
            operator_stack.pop()  # pop '('
        else:
            raise ValueError(f"Unknown token {t}")
    while operator_stack:
        top = operator_stack.pop()
        if top in '()':
            raise ValueError("Mismatched parentheses")
        rpn_output_array.append(top)
    return rpn_output_array

def is_number(s):
    try:
        float(s)
        return True
    except:
        return False

# ---------- Evaluate RPN ----------
def eval_rpn(rpn_array):
    """Evaluate postfix (RPN) token array using an operand stack."""
    operand_stack = []  # operand stack
    for t in rpn_array:
        if is_number(t):
            operand_stack.append(float(t))
        else:
            if len(operand_stack) < 2:
                raise ValueError("Malformed expression")
            b = operand_stack.pop()
            a = operand_stack.pop()
            res = apply_op(a, b, t)
            operand_stack.append(res)
    if len(operand_stack) != 1:
        raise ValueError("Malformed expression after evaluation")
    return operand_stack[0]

def apply_op(a, b, op):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/':
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b
    if op == '^': return math.pow(a, b)
    raise ValueError(f"Unknown operator {op}")

# ---------- Interactive calculator with history stack ----------
def calculator_loop():
    print("Calculator (type expressions). Commands: history, undo, clear, ans, quit")
    calculation_history_stack = []  # stack storing tuples (expression_string, result)
    last_result = None

    while True:
        try:
            inp = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if not inp:
            continue

        cmd = inp.lower()
        if cmd == 'quit' or cmd == 'exit':
            print("Bye.")
            break
        if cmd == 'history':
            if not calculation_history_stack:
                print("(no history)")
            else:
                for i, (expr, res) in enumerate(reversed(calculation_history_stack), 1):
                    print(f"{i}: {expr} = {res}")
            continue
        if cmd == 'clear':
            calculation_history_stack.clear()
            last_result = None
            print("History cleared.")
            continue
        if cmd == 'undo':
            if not calculation_history_stack:
                print("Nothing to undo.")
            else:
                popped = calculation_history_stack.pop()
                last_result = calculation_history_stack[-1][1] if calculation_history_stack else None
                print(f"Undid: {popped[0]} = {popped[1]}")
            continue

        # replace 'ans' (case-insensitive) tokens with last_result if present
        # simple approach: allow user to type 'ans' as a token
        if 'ans' in inp.lower():
            if last_result is None:
                print("No previous answer (ans) available.")
                continue
            # replace bare word 'ans' with numeric literal of last_result
            # simple token-based replace (not perfect but works for many cases)
            inp = replace_ans_token(inp, last_result)

        # Evaluate expression
        try:
            token_array = tokenize(inp)               # array of tokens
            rpn_array = infix_to_rpn(token_array)      # uses operator stack internally
            result = eval_rpn(rpn_array)               # uses operand stack internally
            # push to history stack (previous steps)
            calculation_history_stack.append((inp, result))
            last_result = result
            print(result)
        except Exception as e:
            print("Error:", e)

def replace_ans_token(s, value):
    # replace occurrences of ans as a standalone token (surrounded by non-alnum or start/end)
    import re
    def repl(m):
        return str(value)
    return re.sub(r'(?i)\bans\b', repl, s)

if __name__ == "__main__":
    calculator_loop()
