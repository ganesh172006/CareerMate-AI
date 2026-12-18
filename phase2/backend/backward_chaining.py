from .unification import parse_term,unify,apply_subst,format_term,format_subst

def backward_chain(kb, goal, max_depth=12):
    target=parse_term(goal); trace=[]
    def prove(g, subst, depth, ancestors):
        g=apply_subst(g,subst); label=format_term(g)
        if depth>max_depth or label in ancestors:return None
        for fact in kb.facts:
            s=unify(g,fact,subst)
            if s is not None:
                node={'goal':label,'source':'fact','fact':format_term(fact),'substitutions':format_subst(s),'children':[]}
                trace.append(node);return s,node
        for rule in kb.rules:
            s=unify(g,rule.conclusion,subst)
            if s is None:continue
            children=[];current=s;ok=True
            for premise in rule.premises:
                result=prove(apply_subst(premise,current),current,depth+1,ancestors|{label})
                if result is None:ok=False;break
                current,nodechild=result;children.append(nodechild)
            if ok:
                node={'goal':label,'source':'rule','rule':rule.name,'substitutions':format_subst(current),'children':children}
                trace.append(node);return current,node
        return None
    result=prove(target,{},0,set())
    return {'status':'PROVED' if result else 'NOT PROVED','substitutions':format_subst(result[0]) if result else {},'tree':result[1] if result else {'goal':goal,'source':'unproved','children':[]},'trace':trace}
