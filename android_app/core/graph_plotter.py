import ast
import math
import operator

BIN = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.Pow: operator.pow, ast.Mod: operator.mod,
}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
FUNCS = {
    "sqrt": math.sqrt,
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "log": math.log10, "ln": math.log,
    "abs": abs, "exp": math.exp,
}
CONSTANTS = {"pi": math.pi, "e": math.e}

def evaluate_function(expression, x):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Enter a function.")
    if len(expression) > 150:
        raise ValueError("Function is too long.")
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise ValueError("X must be a finite number.")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError):
        raise ValueError("Invalid function expression.")
    if sum(1 for _ in ast.walk(tree)) > 80:
        raise ValueError("Function is too complex.")

    def calc(node):
        if isinstance(node, ast.Expression):
            return calc(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            result = node.value
        elif isinstance(node, ast.Name):
            if node.id == "x":
                result = x
            elif node.id in CONSTANTS:
                result = CONSTANTS[node.id]
            else:
                raise ValueError("Unknown variable or constant.")
        elif isinstance(node, ast.BinOp) and type(node.op) in BIN:
            left, right = calc(node.left), calc(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large.")
            result = BIN[type(node.op)](left, right)
        elif isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            result = UNARY[type(node.op)](calc(node.operand))
        elif isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in FUNCS:
                raise ValueError("Function not allowed.")
            if node.keywords or len(node.args) != 1:
                raise ValueError("Use functions with one argument.")
            result = FUNCS[node.func.id](calc(node.args[0]))
        else:
            raise ValueError("Unsupported expression.")
        if isinstance(result, bool) or not isinstance(result, (int, float)) or not math.isfinite(result):
            raise ValueError("Non-finite result.")
        return float(result)

    try:
        return calc(tree)
    except (TypeError, OverflowError, ZeroDivisionError, ValueError) as error:
        if isinstance(error, ValueError):
            raise
        raise ValueError(str(error))

def plot_graph(expressions, xmin=-10, xmax=10, ymin=-10, ymax=10,
               width=61, height=21):
    if isinstance(expressions, str):
        expressions = [expressions]
    if not isinstance(expressions, (list, tuple)) or not 1 <= len(expressions) <= 5:
        raise ValueError("Provide between 1 and 5 functions.")
    if any(not isinstance(expr, str) or not expr.strip() for expr in expressions):
        raise ValueError("Every graph function must be non-empty text.")
    ranges = (xmin, xmax, ymin, ymax)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in ranges):
        raise ValueError("Graph ranges must be finite numbers.")
    if xmin >= xmax or ymin >= ymax:
        raise ValueError("Minimum must be less than maximum.")
    if type(width) is not int or type(height) is not int or width < 20 or width > 121 or height < 10 or height > 41:
        raise ValueError("Graph dimensions are outside allowed limits.")

    grid = [[" " for _ in range(width)] for _ in range(height)]
    xzero = round((0 - xmin) / (xmax - xmin) * (width - 1))
    yzero = round((ymax - 0) / (ymax - ymin) * (height - 1))
    if 0 <= yzero < height:
        for col in range(width):
            grid[yzero][col] = "-"
    if 0 <= xzero < width:
        for row in range(height):
            grid[row][xzero] = "|"
    if 0 <= xzero < width and 0 <= yzero < height:
        grid[yzero][xzero] = "+"

    symbols = "*ox+#"
    plotted = 0
    for index, expression in enumerate(expressions):
        for col in range(width):
            x = xmin + col * (xmax - xmin) / (width - 1)
            try:
                y = evaluate_function(expression, x)
            except (ValueError, OverflowError):
                continue
            if ymin <= y <= ymax:
                row = round((ymax - y) / (ymax - ymin) * (height - 1))
                if 0 <= row < height:
                    if grid[row][col] != "+":
                        grid[row][col] = symbols[index]
                    plotted += 1
    if plotted == 0:
        raise ValueError("No function points fall inside the selected range.")
    return "\n".join("".join(row).rstrip() for row in grid)
