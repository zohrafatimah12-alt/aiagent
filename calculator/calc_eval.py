import sys
import math

def evaluate_expression(expr):
    """
    Evaluate a mathematical expression given as a string.
    This function uses Python's eval with a restricted namespace for safety.
    It supports basic arithmetic, parentheses, and common math functions.
    """
    # Allowed names for evaluation
    allowed = {
        "abs": abs,
        "min": min,
        "max": max,
        "pow": pow,
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "pi": math.pi,
        "e": math.e,
    }
    # Evaluate the expression
    try:
        result = eval(expr, {"__builtins__": None}, allowed)
        return result
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python calc_eval.py '<expression>'")
        sys.exit(1)
    expr = sys.argv[1]
    result = evaluate_expression(expr)
    print(f"Expression: {expr}")
    print(f"Result: {result}")