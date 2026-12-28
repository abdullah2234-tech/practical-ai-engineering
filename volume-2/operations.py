"""Only these author-reviewed expressions may reach the code writer."""

# input kind, output kind, fixed expression
OPS = {
    'trim': ('text','text','v.strip()'),
    'lower': ('text','text','v.lower()'),
    'upper': ('text','text','v.upper()'),
    'spaces': ('text','text','" ".join(v.split())'),
    'dash': ('text','text','v.replace(" ", "-")'),
    'letters': ('text','text','"".join(c for c in v if c.isalpha())'),
    'digits': ('text','text','"".join(c for c in v if c.isdigit())'),
    'reverse': ('text','text','v[::-1]'),
    'length': ('text','number','len(v)'),
    'words': ('text','number','len(v.split())'),
    'positive': ('numbers','numbers','[a for a in v if a > 0]'),
    'even': ('numbers','numbers','[a for a in v if a % 2 == 0]'),
    'odd': ('numbers','numbers','[a for a in v if a % 2 != 0]'),
    'unique': ('numbers','numbers','list(dict.fromkeys(v))'),
    'sort': ('numbers','numbers','sorted(v)'),
    'descending': ('numbers','numbers','sorted(v, reverse=True)'),
    'magnitudes': ('numbers','numbers','[abs(a) for a in v]'),
    'total': ('numbers','number','sum(v)'),
    'count': ('numbers','number','len(v)'),
    'double': ('number','number','v * 2'),
    'square': ('number','number','v * v'),
    'absolute': ('number','number','abs(v)'),
    'next': ('number','number','v + 1'),
    'previous': ('number','number','v - 1'),
}

def source(steps):
    if not 1 <= len(steps) <= 4:
        raise ValueError('Choose one to four operations')
    lines = ['def solve(x):', '    v = x']
    previous = None
    for op in steps:
        start, end, expression = OPS[op]
        if previous and previous != start:
            raise ValueError('Incompatible steps')
        lines.append('    v = ' + expression)
        previous = end
    return '\n'.join(lines + ['    return v', ''])

def candidates(start, end, depth=3):
    if not 1 <= depth <= 4:
        raise ValueError('Depth must be 1 to 4')
    def extend(kind, steps):
        if steps and kind == end:
            yield steps
        if len(steps) < depth:
            for op, (a,b,_) in OPS.items():
                if a == kind:
                    yield from extend(b, steps+(op,))
    yield from extend(start, ())

def simulate(steps, x):
    # The compiler sees only trusted templates. Input examples stay data.
    scope = {}
    exec(compile(source(steps), '<generated>', 'exec'), scope)
    return scope['solve'](x)
