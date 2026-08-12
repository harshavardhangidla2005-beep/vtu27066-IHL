import ast, operator as op
from datetime import datetime
OPS={ast.Add:op.add,ast.Sub:op.sub,ast.Mult:op.mul,ast.Div:op.truediv,ast.Mod:op.mod,ast.Pow:op.pow,ast.USub:op.neg,ast.UAdd:op.pos}
def _eval(n):
    if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)): return n.value
    if isinstance(n,ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](_eval(n.operand))
    if isinstance(n,ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](_eval(n.left),_eval(n.right))
    raise ValueError("Only basic arithmetic is supported.")
def calculator(expression): return _eval(ast.parse(expression.strip(),mode="eval").body)
def get_local_time(): return datetime.now().astimezone().isoformat(timespec="seconds")
TOOLS=[{"type":"function","function":{"name":"calculator","description":"Accurately calculate basic arithmetic.","parameters":{"type":"object","properties":{"expression":{"type":"string"}},"required":["expression"]}}},
{"type":"function","function":{"name":"get_local_time","description":"Get the computer local date and time.","parameters":{"type":"object","properties":{}}}}]
