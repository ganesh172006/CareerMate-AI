"""Small, curated first-order-logic knowledge base for CareerMate AI."""
from dataclasses import dataclass
from .unification import parse_term, Term, Var, unify, format_term

@dataclass(frozen=True)
class Rule:
    name: str
    premises: tuple
    conclusion: Term

class KnowledgeBase:
    def __init__(self):
        self.facts = []
        self.rules = []
        self._seed()

    def add_fact(self, fact):
        term = parse_term(fact) if isinstance(fact, str) else fact
        def has_var(value):
            return isinstance(value, Var) or (isinstance(value, Term) and any(has_var(a) for a in value.args))
        if any(has_var(arg) for arg in term.args):
            raise ValueError('Stored facts must be ground')
        if term not in self.facts:
            self.facts.append(term)
        return term

    def remove_fact(self, fact):
        term = parse_term(fact) if isinstance(fact, str) else fact
        if term in self.facts:
            self.facts.remove(term)
            return True
        return False

    def search_facts(self, query):
        query = parse_term(query) if isinstance(query, str) else query
        return [fact for fact in self.facts if unify(query, fact) is not None]

    def query(self, query):
        return self.search_facts(query)

    def add_rule(self, name, premises, conclusion):
        premises = tuple(parse_term(x) if isinstance(x, str) else x for x in premises)
        conclusion = parse_term(conclusion) if isinstance(conclusion, str) else conclusion
        rule = Rule(name, premises, conclusion)
        self.rules.append(rule)
        return rule

    def display_facts(self):
        return [format_term(fact) for fact in self.facts]

    def display_rules(self):
        return [{'name': r.name, 'if': [format_term(p) for p in r.premises], 'then': format_term(r.conclusion)} for r in self.rules]

    def _seed(self):
        facts = [
            # Programming languages
            'has_topic(Java,OOP)', 'has_topic(Java,Inheritance)', 'has_topic(Java,Polymorphism)',
            'has_topic(Java,Encapsulation)', 'has_topic(Python,Variables)', 'has_topic(Python,Functions)',
            'has_topic(Python,Strings)', 'language_type(Java,Object_Oriented)',
            'language_type(Python,Multi_Paradigm)', 'uses(Java,Bytecode)', 'executes_on(Bytecode,JVM)',
            # OOP
            'is_a(Inheritance,OOP_Concept)', 'is_a(Polymorphism,OOP_Concept)',
            'is_a(Encapsulation,OOP_Concept)', 'is_a(Abstraction,OOP_Concept)',
            'concept_of(Inheritance,OOP)', 'concept_of(Polymorphism,OOP)',
            # Data structures and algorithms
            'is_a(Array,Data_Structure)', 'is_a(Linked_List,Data_Structure)',
            'is_a(Stack,Data_Structure)', 'is_a(Queue,Data_Structure)',
            'is_a(Tree,Data_Structure)', 'is_a(Graph,Data_Structure)',
            'uses(Stack,LIFO)', 'uses(Queue,FIFO)', 'uses(Binary_Search,Sorted_Data)',
            'algorithm_type(Binary_Search,Searching)', 'algorithm_type(Merge_Sort,Sorting)',
            # Core subjects
            'is_a(Primary_Key,DBMS_Concept)', 'is_a(Foreign_Key,DBMS_Concept)', 'is_a(String,Data_Type)',
            'os_function(Process_Management)', 'os_function(Memory_Management)',
            'protocol_layer(TCP,Transport)', 'protocol_layer(HTTP,Application)',
            # Placement and interview preparation
            'includes(Interview_Preparation,Technical_Interview)',
            'includes(Interview_Preparation,Aptitude)', 'includes(Interview_Preparation,HR_Interview)',
            'requires(Technical_Interview,DSA)', 'requires(Technical_Interview,Programming)',
            'requires(Technical_Interview,DBMS)', 'requires(Technical_Interview,Operating_Systems)',
            'requires(Technical_Interview,Computer_Networks)',
        ]
        for fact in facts:
            self.add_fact(fact)

        rules = [
            ('learnable topic', ['learns(Student,Language)', 'has_topic(Language,Topic)'], 'can_learn(Student,Topic)'),
            ('OOP concept', ['is_a(Concept,OOP_Concept)'], 'belongs_to(Concept,OOP)'),
            ('concept membership', ['concept_of(Concept,Area)'], 'belongs_to(Concept,Area)'),
            ('data structure category', ['is_a(Structure,Data_Structure)'], 'is_data_structure(Structure)'),
            ('algorithm category', ['algorithm_type(Algorithm,Category)'], 'is_algorithm_of(Algorithm,Category)'),
            ('data type category', ['is_a(Type,Data_Type)'], 'is_data_type(Type)'),
            ('language category', ['language_type(Language,Type)'], 'is_programming_style(Language,Type)'),
            ('bytecode execution', ['uses(Language,Bytecode)', 'executes_on(Bytecode,JVM)'], 'runs_on_jvm(Language)'),
            ('stack discipline', ['uses(Stack,LIFO)'], 'follows_discipline(Stack,LIFO)'),
            ('queue discipline', ['uses(Queue,FIFO)'], 'follows_discipline(Queue,FIFO)'),
            ('interview preparation', ['includes(Interview_Preparation,Area)'], 'covers(Interview_Preparation,Area)'),
            ('technical interview skills', ['requires(Technical_Interview,Skill)'], 'important_for(Skill,Technical_Interview)'),
        ]
        for name, premises, conclusion in rules:
            self.add_rule(name, premises, conclusion)
