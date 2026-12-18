import unittest
from backend.knowledge_base import KnowledgeBase
from backend.forward_chaining import forward_chain
class TestForward(unittest.TestCase):
 def test_derive(self):
  kb=KnowledgeBase();kb.add_fact('learns(Asha,Java)');r=forward_chain(kb,'can_learn(Asha,Inheritance)');self.assertEqual(r['status'],'PROVED')
if __name__=='__main__':unittest.main()
