from ply.lex import lex

# --- Tokens ---

tokens = [
    'PLUS',
    'NUMBER',
    'SPACE',
    'NEWLINE',
    'COMMENT'
]

# Simple tokens
t_PLUS = r'\+'
t_SPACE = r'\ '
t_ignore_COMMENT = r'\#.*'

# Complex tokens
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t
def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

lexer = lex()
with open("main.j", "r") as file:
    code = file.read()
lexer.input(code)

# Tokenize
while True:
    tok = lexer.token()
    if not tok:
        break      # No more input
    print(tok)
