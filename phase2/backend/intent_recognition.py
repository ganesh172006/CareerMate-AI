from .educational_content import find_topic

def recognize(text, context=None):
    t=text.lower().strip(); topic=find_topic(t)
    if any(x in t for x in ['line by line','explain each line','each line']):return {'intent':'line_by_line','topic':topic}
    if any(x in t for x in ['interview question','interview questions','technical interview']):return {'intent':'interview','topic':topic}
    if any(x in t for x in ['next topic','what next','continue learning']):return {'intent':'next_topic','topic':topic}
    if any(x in t for x in ['give an example','give example','another example','example for','example of']):return {'intent':'example','topic':topic}
    if any(x in t for x in ['learn java','how do i learn','learning path','roadmap']):return {'intent':'learning_path','topic':topic or 'java'}
    if any(x in t for x in ['explain','what is','define','tell me about','describe']):return {'intent':'explain','topic':topic}
    if any(x in t for x in ['reason','prove','logical query','forward chaining','backward chaining','resolution']):return {'intent':'reason','topic':topic}
    if t in ['hi','hello','hey','hii']:return {'intent':'greeting','topic':topic}
    if topic:return {'intent':'explain','topic':topic}
    if context and context.get('current_topic') and any(x in t for x in ['it','that','this']):return {'intent':'followup','topic':context['current_topic']}
    return {'intent':'unknown','topic':None}
