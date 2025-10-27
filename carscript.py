import re

token_specification = [
    ("KEYWORD",   r'(?:#import)\b|\b(ignition|route|speed|distance|model|status|display|scan|traffic_check|detour|cruise|lap|arrive|garage)\b'),
    ("NUMBER",    r'\b\d+(\.\d+)?\b'),
    ("STRING",    r'"[^"]*"'),
    ("IDENT",     r'[A-Za-z_][A-Za-z0-9_]*'),
    ("OP",        r'[+\-*/=<>!]+'),
    ("PUNCT",     r'[(){};,]'),
    ("COMMENT",   r'#.*'),
    ("NEWLINE",   r'\n'),
    ("SKIP",      r'[ \t]+'),
    ("MISMATCH",  r'.'),
]

tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_specification)

def carscript_scanner(code):
    tokens = []
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == "NUMBER":
            value = float(value) if '.' in value else int(value)
        elif kind in ("SKIP", "COMMENT", "NEWLINE"):
            continue
        elif kind == "MISMATCH":
            raise RuntimeError(f"Unexpected character {value!r}")
        tokens.append((kind, value))
    return tokens
if __name__ == "__main__":
    code = '''
#import dashboard

route ignition() {
    model driver = "Max";
    speed finalPosition = race(6);
    display driver + " finished in position " + finalPosition + "!";
}
'''
    for token in carscript_scanner(code):
        print(token)