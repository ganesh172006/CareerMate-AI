import unittest
from backend.unification import *
class TestUnify(unittest.TestCase):
 def test_basic(self):self.assertEqual(format_subst(unify(parse_term('Parent(X,Y)'),parse_term('Parent(Ram,Sita)'))),{'X':'Ram','Y':'Sita'})
 def test_repeated_variable(self):self.assertIsNone(unify(parse_term('same(X,X)'),parse_term('same(Ram,Sita)')))
 def test_occurs(self):self.assertIsNone(unify(parse_term('p(X)'),parse_term('p(f(X))')))
 def test_predicate_mismatch(self):self.assertIsNone(unify(parse_term('p(A)'),parse_term('q(A)')))
if __name__=='__main__':unittest.main()
