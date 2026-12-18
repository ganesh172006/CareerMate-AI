import unittest
from backend.knowledge_base import KnowledgeBase
from backend.resolution import resolution_prove
class TestResolution(unittest.TestCase):
 def test_refutation(self):self.assertEqual(resolution_prove(KnowledgeBase(),'belongs_to(Inheritance,OOP)')['status'],'PROVED')
 def test_no_refutation(self):self.assertEqual(resolution_prove(KnowledgeBase(),'is_mythical(Dragon,Yes)')['status'],'NOT PROVED')
if __name__=='__main__':unittest.main()
