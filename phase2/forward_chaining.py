from .unification import unify, apply_subst, format_term, format_subst, Var

def _solve(premises,facts,subst=None,trace=None):
    subst=dict(subst or {});trace=trace if trace is not None else []
    if not premises:return [subst]
    first=apply_subst(premises[0],subst);out=[]
    for fact in facts:
        s=unify(first,fact,subst)
        if s is not None:
            trace.append({'goal':format_term(first),'matched':format_term(fact),'substitutions':format_subst(s)})
            out.extend(_solve(premises[1:],facts,s,trace))
    return out

def forward_chain(kb, goal=None, max_rounds=30):
    facts=list(kb.facts);known=set(facts);steps=[]
    for round_no in range(max_rounds):
        additions=[]
        for rule in kb.rules:
            traces=[]
            for subst in _solve(rule.premises,facts,trace=traces):
                derived=apply_subst(rule.conclusion,subst)
                if not any(isinstance(a,Var) for a in derived.args) and derived not in known:
                    additions.append(derived);known.add(derived)
                    steps.append({'round':round_no+1,'rule':rule.name,'premises':[format_term(apply_subst(p,subst)) for p in rule.premises],'derived':format_term(derived),'substitutions':{k:format_term(v) for k,v in subst.items()}})
        if not additions:break
        facts.extend(additions)
        if goal:
            from .unification import parse_term
            q=parse_term(goal)
            if any(unify(q,f) is not None for f in facts):break
    proved=bool(goal and any(unify(parse_term(goal),f) is not None for f in facts))
    return {'status':'PROVED' if proved else ('NOT PROVED' if goal else 'COMPLETED'),'facts':[format_term(f) for f in facts],'steps':steps,'reasoning_tree':steps}
