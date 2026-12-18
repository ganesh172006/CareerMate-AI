"""First-order term parsing and Robinson unification with an occurs check."""
import re
from dataclasses import dataclass
from typing import Union

@dataclass(frozen=True)
class Var:
    name: str
@dataclass(frozen=True)
class Atom:
    name: str
@dataclass(frozen=True)
class Term:
    predicate: str
    args: tuple

TermLike = Union[Var, Atom, Term]

def parse_term(value: str) -> Term:
    value=value.strip()
    m=re.fullmatch(r'([A-Za-z][A-Za-z0-9_]*)\s*\((.*)\)', value)
    if not m: raise ValueError(f"Invalid predicate expression: {value}")
    pred, raw=m.groups(); args=[]
    if raw.strip():
        depth=0; start=0
        for i,ch in enumerate(raw):
            if ch=='(': depth+=1
            elif ch==')': depth-=1
            elif ch==',' and depth==0:
                args.append(parse_arg(raw[start:i])); start=i+1
        args.append(parse_arg(raw[start:]))
    return Term(pred,tuple(args))

def parse_arg(s):
    s=s.strip()
    if '(' in s: return parse_term(s)
    if s in {'X','Y','Z','A','B','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W'} or s in {'Student','Language','Topic','Subtopic','Concept','Paradigm','Skill','Structure','Algorithm','Category','Protocol','Layer','Key','Command','Current','Next','Placement','Type','Feature','Area'}: return Var(s)
    if not s: raise ValueError('Empty argument')
    return Atom(s)

def walk(x, subst):
    while isinstance(x,Var) and x.name in subst: x=subst[x.name]
    return x

def occurs(name, x, subst):
    x=walk(x,subst)
    if isinstance(x,Var): return x.name==name
    if isinstance(x,Term): return any(occurs(name,a,subst) for a in x.args)
    return False

def unify(x,y,subst=None):
    """Return substitution dict, or None if unification fails."""
    s=dict(subst or {})
    stack=[(x,y)]
    while stack:
        a,b=stack.pop();a=walk(a,s);b=walk(b,s)
        if a==b: continue
        if isinstance(a,Var):
            if occurs(a.name,b,s): return None
            s[a.name]=b
        elif isinstance(b,Var):
            if occurs(b.name,a,s): return None
            s[b.name]=a
        elif isinstance(a,Atom) and isinstance(b,Atom): return None
        elif isinstance(a,Term) and isinstance(b,Term):
            if a.predicate!=b.predicate or len(a.args)!=len(b.args): return None
            stack.extend(zip(a.args,b.args))
        else: return None
    return s

def apply_subst(x, subst):
    x=walk(x,subst)
    if isinstance(x,Term): return Term(x.predicate,tuple(apply_subst(a,subst) for a in x.args))
    return x

def format_term(x):
    if isinstance(x,Var): return x.name
    if isinstance(x,Atom): return x.name
    return f"{x.predicate}({', '.join(format_term(a) for a in x.args)})"

def format_subst(s): return {k:format_term(apply_subst(v,s)) for k,v in s.items()}
