import unittest
from backend.knowledge_base import KnowledgeBase
from backend.backward_chaining import backward_chain
class TestBackward(unittest.TestCase):
 def test_prove_rule(self):
  kb=KnowledgeBase();r=backward_chain(kb,'belongs_to(Inheritance,OOP)');self.assertEqual(r['status'],'PROVED')
 def test_not_proved(self):self.assertEqual(backward_chain(KnowledgeBase(),'has_superpower(Unicorn,Yes)')['status'],'NOT PROVED')
if __name__=='__main__':unittest.main()
