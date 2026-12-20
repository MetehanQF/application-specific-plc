import re

TOK = re.compile(r'\s*(?:(\()|(\))|("(?:[^"\\]|\\.)*")|([^\s()"]+))')
BS = chr(92)


class Sym(str):
    pass


def unq(s):
    out, i = [], 0
    while i < len(s):
        if s[i] == BS and i + 1 < len(s):
            c = s[i + 1]
            out.append({'n': '\n', 't': '\t'}.get(c, c))
            i += 2
        else:
            out.append(s[i])
            i += 1
    return ''.join(out)


def parse(text):
    pos = 0
    stack = [[]]
    n = len(text)
    while pos < n:
        m = TOK.match(text, pos)
        if not m:
            break
        pos = m.end()
        if m.group(1):
            stack.append([])
        elif m.group(2):
            x = stack.pop()
            stack[-1].append(x)
        elif m.group(3) is not None:
            stack[-1].append(unq(m.group(3)[1:-1]))
        elif m.group(4) is not None:
            stack[-1].append(Sym(m.group(4)))
    return stack[0][0]


def q(s):
    return '"' + s.replace(BS, BS + BS).replace('"', BS + '"').replace('\n', BS + 'n') + '"'


def num(x):
    s = f'{x:.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def dump(x, ind=0):
    if isinstance(x, list):
        if all(not isinstance(e, list) for e in x):
            return '(' + ' '.join(dump(e) for e in x) + ')'
        out = '(' + ' '.join(dump(e) for e in x if not isinstance(e, list))
        for e in x:
            if isinstance(e, list):
                out += '\n' + '\t' * (ind + 1) + dump(e, ind + 1)
        return out + '\n' + '\t' * ind + ')'
    if isinstance(x, Sym):
        return str(x)
    if isinstance(x, bool):
        return 'yes' if x else 'no'
    if isinstance(x, (int, float)):
        return num(x)
    return q(x)


def find(node, key):
    return [e for e in node if isinstance(e, list) and e and e[0] == key]


def find1(node, key):
    r = find(node, key)
    return r[0] if r else None


_cache = {}


def lib_symbol(libpath, libname, name):
    if libpath not in _cache:
        _cache[libpath] = parse(open(libpath, encoding='utf-8').read())
    lib = _cache[libpath]
    syms = {s[1]: s for s in find(lib, 'symbol')}
    s = syms[name]
    ext = find1(s, 'extends')
    if ext:
        parent = syms[ext[1]]
        assert not find1(parent, 'extends')
        props = {p[1]: p for p in find(s, 'property')}
        out = [Sym('symbol'), name]
        for e in parent[2:]:
            if isinstance(e, list) and e[0] == 'property':
                if e[1] in props:
                    out.append(props.pop(e[1]))
                else:
                    out.append(e)
            elif isinstance(e, list) and e[0] == 'symbol':
                sub = list(e)
                sub[1] = name + sub[1][len(ext[1]):]
                out.append(sub)
            else:
                out.append(e)
        for p in props.values():
            out.append(p)
        s = out
    s = list(s)
    s[1] = f'{libname}:{name}'
    return s


def pins(sym):
    res = []

    def walk(n):
        for e in n:
            if isinstance(e, list):
                if e and e[0] == 'pin':
                    at = find1(e, 'at')
                    nm = find1(e, 'name')
                    nb = find1(e, 'number')
                    ang = int(float(at[3])) if len(at) > 3 else 0
                    res.append((nb[1], nm[1], float(at[1]), float(at[2]), ang, str(e[1])))
                else:
                    walk(e)

    walk(sym)
    return res
