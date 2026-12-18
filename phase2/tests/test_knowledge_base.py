import unittest
from backend.knowledge_base import KnowledgeBase
class TestKB(unittest.TestCase):
 def test_seed_counts(self):
  kb=KnowledgeBase();self.assertLessEqual(len(kb.facts),45);self.assertLessEqual(len(kb.rules),12)
 def test_add_remove_search(self):
  kb=KnowledgeBase();kb.add_fact('likes(Ram,Tea)');self.assertEqual(len(kb.search_facts('likes(Ram,X)')),1);self.assertTrue(kb.remove_fact('likes(Ram,Tea)'))
if __name__=='__main__':unittest.main()
