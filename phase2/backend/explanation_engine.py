def render_reasoning(result):
    lines=[f"**Proof status: {result['status']}**"]
    if result.get('steps'):
        lines.append('**Inference trace**')
        for s in result['steps'][:30]:
            lines.append(f"{s.get('step',s.get('round',''))}. {s.get('rule',s.get('operation','inference'))}: {s.get('derived',s.get('goal',''))} — substitutions: `{s.get('substitutions',{})}`")
    else:lines.append('No inference steps were available for this query.')
    return '\n'.join(lines)
