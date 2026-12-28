import ast
import math
import operator


BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _factorial(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Factorial requires a non-negative integer.")

    if not math.isfinite(value) or value < 0 or not float(value).is_integer():
        raise ValueError("Factorial requires a non-negative integer.")

    number = int(value)

    if number > 170:
        raise ValueError("Factorial is limited to 170.")

    return math.factorial(number)


def _tangent(value):
    angle = value % 180

    if math.isclose(angle, 90, rel_tol=0, abs_tol=1e-12):
        raise ValueError("Tangent is undefined at this angle.")

    return math.tan(math.radians(value))


FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": _tangent,
    "asin": lambda x: math.degrees(math.asin(x)),
    "acos": lambda x: math.degrees(math.acos(x)),
    "atan": lambda x: math.degrees(math.atan(x)),
    "log": math.log10,
    "ln": math.log,
    "abs": abs,
    "exp": math.exp,
    "factorial": _factorial,
    "floor": math.floor,
    "ceil": math.ceil,
    "round": round,
}

CONSTANTS = {"pi": math.pi, "e": math.e}


def evaluate_expression(expression):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Enter a mathematical expression.")

    if len(expression) > 250:
        raise ValueError("Expression is too long.")

    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError:
        raise ValueError("Invalid mathematical expression.")

    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("Expression is too complex.")

    def calculate(node):
        if isinstance(node, ast.Expression):
            return calculate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            result = node.value

        elif isinstance(node, ast.Name) and node.id in CONSTANTS:
            result = CONSTANTS[node.id]

        elif isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            left = calculate(node.left)
            right = calculate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            result = BINARY[type(node.op)](left, right)

        elif isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            result = UNARY[type(node.op)](calculate(node.operand))

        elif isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in FUNCTIONS:
                raise ValueError("Function not allowed.")

            if node.keywords:
                raise ValueError("Keyword arguments are not supported.")

            args = [calculate(arg) for arg in node.args]

            if node.func.id == "round":
                if len(args) not in (1, 2):
                    raise ValueError("round() requires one or two arguments.")
            elif len(args) != 1:
                raise ValueError(f"{node.func.id}() requires exactly one argument.")

            result = FUNCTIONS[node.func.id](*args)

        else:
            raise ValueError("Unsupported expression or operation.")

        if isinstance(result, bool) or not isinstance(result, (int, float)):
            raise ValueError("Invalid result.")

        if not math.isfinite(result):
            raise ValueError("Result is not finite.")

        return result

    try:
        return calculate(tree)
    except (TypeError, ZeroDivisionError, OverflowError) as error:
        raise ValueError(str(error))


def run_smart_expression():
    print("\n=== SMART EXPRESSION CALCULATOR ===")
    print("Examples: 25 * (8 + 2), sqrt(144), sin(30), log(100)")
    print("Angles for trig functions are in degrees.")

    expression = input("Expression: ")

    try:
        print("Result:", evaluate_expression(expression))
    except (ValueError, OverflowError) as error:
        print("Error:", error)
