"""Resolution for function-free Horn clauses (positive body, one head)."""
from .unification import parse_term,unify,apply_subst,format_term,format_subst,Term

def _fresh(term, suffix):
    from .unification import Var,Atom
    if isinstance(term,Var):return Var(term.name+'_'+str(suffix))
    if isinstance(term,Atom):return term
    return Term(term.predicate,tuple(_fresh(a,suffix) for a in term.args))

def resolution_prove(kb, goal, max_steps=500):
    """Refutation via goal-directed Horn resolution; each step resolves a goal with a fact/rule head."""
    target=parse_term(goal);steps=[];counter=0
    def prove(g,depth,ancestors):
        nonlocal counter
        name=format_term(g)
        if depth>20 or name in ancestors:return None
        for fact in kb.facts:
            counter+=1;s=unify(g,fact)
            if s is not None:
                steps.append({'step':len(steps)+1,'operation':'resolve','goal':name,'clause':format_term(fact),'substitutions':format_subst(s),'result':'empty goal set'})
                return s,{'goal':name,'resolved_by':format_term(fact),'children':[]}
        for rule in kb.rules:
            counter+=1;suffix=counter
            head=_fresh(rule.conclusion,suffix);body=tuple(_fresh(p,suffix) for p in rule.premises)
            s=unify(g,head)
            if s is None:continue
            children=[];combined=dict(s);ok=True
            for subgoal in body:
                result=prove(apply_subst(subgoal,combined),depth+1,ancestors|{name})
                if result is None:ok=False;break
                child_sub,child=result;combined.update(child_sub);children.append(child)
            if ok:
                steps.append({'step':len(steps)+1,'operation':'resolve','goal':name,'clause':f"{', '.join(format_term(x) for x in body)} -> {format_term(head)}",'substitutions':format_subst(combined),'result':'empty goal set'})
                return combined,{'goal':name,'resolved_by':rule.name,'children':children}
        return None
    result=prove(target,0,set())
    return {'status':'PROVED' if result else 'NOT PROVED','method':'Goal-directed SLD resolution (Horn-clause subset)','negated_goal':f'NOT({goal})','empty_clause_derived':bool(result),'steps':steps,'tree':result[1] if result else {'goal':goal,'source':'no refutation found','children':[]},'note':'NOT PROVED means this procedure did not derive a contradiction; it does not establish that the goal is false.'}
