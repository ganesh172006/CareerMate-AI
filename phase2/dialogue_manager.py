from .intent_recognition import recognize
from .educational_content import TOPICS,topic_response
from .knowledge_base import KnowledgeBase
from .backward_chaining import backward_chain
from .unification import format_term, Atom

INTERVIEWS={
'java':[('What is the JVM?','The Java Virtual Machine executes Java bytecode and enables platform independence.'),('What is the difference between JDK, JRE and JVM?','JVM executes bytecode; JRE provides the JVM and runtime libraries; JDK includes development tools such as the compiler plus the runtime.'),('What is method overloading?','Defining methods with the same name but different parameter lists in the same class.'),('What is method overriding?','A subclass supplies a new implementation of an inherited method with a compatible signature.'),('Why is Java platform independent?','Java source is compiled to bytecode, which can run on any compatible JVM.')],
'general':[('What is time complexity?','Time complexity describes how an algorithm’s running time grows with input size.'),('What is a primary key?','A primary key uniquely identifies each row in a relational table and cannot contain NULL.'),('What is a process?','A process is a program in execution with its own process state and resources.'),('What is TCP?','TCP is a connection-oriented transport protocol that provides reliable, ordered byte-stream delivery.'),('What is normalization?','Normalization organizes relational tables to reduce redundancy and update anomalies.')]
}
# A topic-level query maps each educational subject to a real FOL goal and
# a deliberately unsupported comparison goal. The latter is reported as
# NOT PROVED, never as logically false.
TOPIC_GOALS={
 'java':('runs_on_jvm(Java)','supports(Java,Multiple_Inheritance)'),
 'python':('is_data_type(String)','supports(Python,Multiple_Inheritance)'),
 'oop':('belongs_to(Inheritance,OOP)','belongs_to(Composition,OOP)'),
 'inheritance':('belongs_to(Inheritance,OOP)','supports(Inheritance,Multiple_Inheritance)'),
 'polymorphism':('belongs_to(Polymorphism,OOP)','belongs_to(Polymorphism,Database)'),
 'encapsulation':('provides(Encapsulation,Data_Hiding)','provides(Encapsulation,Memory_Leakage)'),
 'abstraction':('belongs_to(Abstraction,OOP)','belongs_to(Abstraction,Networking)'),
 'dsa':('is_data_structure(Linked_List)','is_data_structure(Scalar)'),
 'data structures':('is_data_structure(Linked_List)','is_data_structure(Scalar)'),
 'string':('is_data_type(String)','is_data_type(Linked_List)'),
 'arrays':('is_data_structure(Array)','is_data_structure(Scalar)'),
 'stacks':('is_data_structure(Stack)','is_data_structure(Scalar)'),
 'queues':('is_data_structure(Queue)','is_data_structure(Scalar)'),
 'linked lists':('is_data_structure(Linked_List)','is_data_structure(Scalar)'),
 'dbms':('is_core_subject(DBMS)','is_core_subject(Compiler)'),
 'sql':('is_sql_command(SELECT)','is_sql_command(WHILE)'),
 'operating systems':('is_core_subject(OS)','is_core_subject(Compiler)'),
 'computer networks':('belongs_to_layer(TCP,Transport)','belongs_to_layer(TCP,Application)'),
 'artificial intelligence':('is_ai_area(Reasoning)','is_ai_area(Painting)'),
 'machine learning':('is_ml_type(Supervised_Learning)','is_ml_type(Manual_Coding)'),
 'sorting':('is_algorithm_of(Quick_Sort,Sorting)','is_algorithm_of(Quick_Sort,Searching)'),
 'searching':('is_algorithm_of(Binary_Search,Searching)','is_algorithm_of(Binary_Search,Sorting)'),
}

def _tree_lines(node, depth=0):
    if not isinstance(node,dict): return []
    prefix='  '*depth
    label=node.get('goal','?')
    if node.get('source')=='fact':
        line=f"{prefix}GOAL {label} ← FACT {node.get('fact','')}"
    elif node.get('source')=='rule':
        line=f"{prefix}GOAL {label} ← RULE {node.get('rule','')}"
    elif node.get('resolved_by'):
        line=f"{prefix}GOAL {label} ← {node.get('resolved_by')}"
    else:
        line=f"{prefix}GOAL {label} ← {node.get('source','unproved')}"
    out=[line]
    for child in node.get('children',[]): out.extend(_tree_lines(child,depth+1))
    return out

def _topic_knowledge_report(kb, topic):
    """Return only the stored facts and applicable FOL rules for a topic."""
    aliases = {
        'java': {'Java', 'OOP', 'Inheritance', 'Polymorphism', 'Encapsulation', 'Bytecode', 'JVM'},
        'python': {'Python', 'Variables', 'Functions', 'Strings'},
        'oop': {'OOP', 'Inheritance', 'Polymorphism', 'Encapsulation', 'Abstraction'},
        'inheritance': {'Inheritance', 'OOP'},
        'polymorphism': {'Polymorphism', 'OOP'},
        'encapsulation': {'Encapsulation', 'OOP'},
        'abstraction': {'Abstraction', 'OOP'},
        'dsa': {'Array', 'Linked_List', 'Stack', 'Queue', 'Tree', 'Graph', 'Binary_Search', 'Merge_Sort', 'Data_Structure', 'DSA'},
        'data structures': {'Array', 'Linked_List', 'Stack', 'Queue', 'Tree', 'Graph', 'Data_Structure'},
        'linked lists': {'Linked_List'}, 'arrays': {'Array'}, 'stacks': {'Stack'}, 'queues': {'Queue'},
        'string': {'String', 'Strings', 'Python'},
        'dbms': {'DBMS', 'Primary_Key', 'Foreign_Key'},
        'operating systems': {'OS', 'Operating_System', 'Process_Management', 'Memory_Management'},
        'computer networks': {'CN', 'Computer_Networks', 'TCP', 'HTTP'},
        'interview preparation': {'Interview_Preparation', 'Technical_Interview', 'Aptitude', 'HR_Interview', 'DSA', 'Programming', 'DBMS', 'Operating_Systems', 'Computer_Networks'},
        'artificial intelligence': {'AI', 'Reasoning', 'Knowledge_Representation', 'Machine_Learning'},
        'machine learning': {'Machine_Learning'},
        'sorting': {'Sorting', 'Merge_Sort'}, 'searching': {'Searching', 'Binary_Search'},
    }
    rule_groups = {
        'java': {'language category', 'bytecode execution', 'language supports feature', 'learnable topic'},
        'python': {'language category', 'learnable topic'},
        'oop': {'OOP concept', 'concept membership'},
        'inheritance': {'OOP concept', 'concept membership'},
        'polymorphism': {'OOP concept', 'concept membership'},
        'encapsulation': {'OOP concept', 'concept membership'},
        'abstraction': {'OOP concept', 'concept membership'},
        'dsa': {'data structure category', 'algorithm category', 'stack discipline', 'queue discipline'},
        'data structures': {'data structure category', 'stack discipline', 'queue discipline'},
        'linked lists': {'data structure category'}, 'arrays': {'data structure category'},
        'stacks': {'data structure category', 'stack discipline'}, 'queues': {'data structure category', 'queue discipline'},
        'string': {'data type category'}, 'dbms': {'database constraint'},
        'operating systems': {'OS topic'}, 'computer networks': {'protocol layer'},
        'interview preparation': {'interview preparation', 'technical interview skills'},
        'artificial intelligence': {'AI area membership'}, 'machine learning': {'machine learning type'},
        'sorting': {'algorithm category'}, 'searching': {'algorithm category', 'binary search precondition'},
    }
    terms = aliases.get(topic, {topic.replace(' ', '_')})
    related_facts = []
    for fact in kb.facts:
        names = {arg.name for arg in fact.args if isinstance(arg, Atom)}
        if names & terms:
            related_facts.append(format_term(fact))
    wanted_rules = rule_groups.get(topic, set())
    related_rules = [r for r in kb.display_rules() if r['name'] in wanted_rules]
    lines = ['**Facts**']
    lines += [f'- `{fact}`' for fact in related_facts] or ['- No matching facts are stored.']
    lines += ['', '**Rules**']
    lines += [f"- {rule['name']}: IF `{' AND '.join(rule['if'])}` THEN `{rule['then']}`." for rule in related_rules] or ['- No matching rules are stored.']
    return '\n'.join(lines)

class DialogueManager:
 def __init__(self,kb=None):self.kb=kb or KnowledgeBase();self.context={'current_topic':None,'previous_question':None,'last_code':None,'examples_seen':0,'history':[]}
 def clear(self):self.context={'current_topic':None,'previous_question':None,'last_code':None,'examples_seen':0,'history':[]}
 def respond(self,message):
    intent=recognize(message,self.context);topic=intent.get('topic') or self.context.get('current_topic');kind=intent['intent'];answer='';proof_status='NOT APPLICABLE'
    if kind=='greeting':answer='Hello! I am CareerMate AI. Ask me about programming, DSA, DBMS, operating systems, networks, AI, or technical interviews.'
    elif kind=='learning_path':
        key=topic if topic in TOPICS else 'java';answer=_topic_knowledge_report(self.kb,key)
        self.context['current_topic']=key
    elif kind=='next_topic':
        if topic in TOPICS and TOPICS[topic]['next']:
            nxt=TOPICS[topic]['next'];answer=f"After **{TOPICS[topic]['title']}**, a useful next step is **{nxt[0]}**. Continue with: "+' → '.join(nxt)+'.'
        else:answer='Choose a topic first (for example, Java, Python, OOP or linked lists), and I can suggest the next step.'
    elif kind=='interview':
        qs=INTERVIEWS['java'] if topic=='java' else INTERVIEWS['general'];answer='**Technical interview questions and answers**\n\n'+'\n\n'.join(f"**Q{i}. {q}**\n{a}" for i,(q,a) in enumerate(qs,1))
    elif kind=='line_by_line':
        code=self.context.get('last_code')
        if code:
            answer='**Line-by-line explanation**\n\n'+'\n'.join(f"{i}. `{line}` — "+self._explain_line(line) for i,line in enumerate(code.splitlines(),1))
        else:answer='I do not have a previous code example in this conversation. Ask for an example first.'
    elif kind=='example':
        if topic not in TOPICS:topic=self.context.get('current_topic')
        if topic in TOPICS:
            d=TOPICS[topic];code=d['code']
            if self.context['examples_seen'] and topic=='python':code='numbers = [2, 4, 6]\ntotal = sum(numbers)\nprint(total)'
            language='java' if topic=='java' else 'python'
            answer=f"**Example: {d['title']}**\n\n```{language}\n{code}\n```\n\n**Expected output**\n```text\n{d['output'] if code==d['code'] else '12'}\n```"
            self.context['last_code']=code;self.context['examples_seen']+=1
        else:answer='Which topic should the example cover? For example, Python, Java, inheritance or linked lists.'
    elif kind=='explain' or kind=='followup':
        if topic in TOPICS:
            answer=_topic_knowledge_report(self.kb,topic)
            self.context['current_topic']=topic;self.context['last_code']=None;self.context['examples_seen']=0
        else:
            answer='No matching topic is stored in the knowledge base. Please ask about a supported topic.'
    elif kind=='reason':
        import re
        m=re.search(r'(?:prove|reason about|query)\s+(.+)',message,re.I)
        goal=m.group(1).strip(' ?.') if m else None
        if goal:
            try:
                result=backward_chain(self.kb,goal);answer=f"**Backward chaining: {result['status']}**\n\nGoal: `{goal}`\n\nSubstitutions: `{result['substitutions']}`\n\nNOT PROVED is not the same as logically false."
            except Exception as e:answer=f"I could not parse that logical query: {e}"
        else:answer='Use a predicate query such as `prove belongs_to(Inheritance,OOP)` or open Logical Reasoning to compare all three methods.'
    else:answer='I can help with Java, Python, OOP, data structures and algorithms, DBMS, operating systems, computer networks, AI and interview preparation. Please ask a specific question.'
    self.context['previous_question']=message;self.context['history'].append({'user':message,'assistant':answer})
    self.context['history']=self.context['history'][-30:]
    return {'answer':answer,'intent':kind,'topic':topic,'proof_status':proof_status,'context':{'current_topic':self.context['current_topic']}}
 def _explain_line(self,line):
    s=line.strip()
    if not s:return 'Blank line separates logical sections.'
    if s.startswith('class '):return 'Declares a class (a blueprint for objects).'
    if s.startswith('def '):return 'Defines a function or method.'
    if s.startswith('print('):return 'Displays a value in the console.'
    if '=' in s:return 'Assigns the expression on the right to the name on the left.'
    if s.startswith('return '):return 'Sends a value back to the caller.'
    if s.startswith('if '):return 'Runs the indented block only when the condition is true.'
    if s.startswith('for ') or s.startswith('while '):return 'Starts a loop over repeated operations.'
    return 'Executes this statement as part of the example.'
