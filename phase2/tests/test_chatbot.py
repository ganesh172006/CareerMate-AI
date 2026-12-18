import unittest
from backend.dialogue_manager import DialogueManager
class TestChat(unittest.TestCase):
 def test_topic_and_followup(self):
  d=DialogueManager();a=d.respond('What is Python?');self.assertEqual(a['topic'],'python');b=d.respond('Explain line by line');self.assertIn('previous code example',b['answer'])
 def test_intents(self):
  d=DialogueManager()
  for q in ['How do I learn Java?','Explain OOP','What is inheritance?','Give an example of polymorphism','What is Python?','Give an example for Python','Explain linked lists','Give interview questions on Java','Explain line by line','What is DBMS?']:
   self.assertTrue(d.respond(q)['answer'])
 def test_additional_topic_aliases(self):
  d=DialogueManager()
  cases=[('explain inheritence','inheritance'),('explain inheritance','inheritance'),('explain dsa','dsa'),('explain string','string'),('what are strings','string')]
  for question, expected in cases:
   result=d.respond(question)
   self.assertEqual(result['topic'],expected,question)
   self.assertIn('**Facts**',result['answer']);self.assertIn('**Rules**',result['answer']);self.assertNotIn('Expected output',result['answer'])
 def test_report_style_knowledge_answer(self):
  d=DialogueManager();result=d.respond('Java')
  answer=result['answer']
  self.assertIn('**Facts**',answer)
  self.assertIn('**Rules**',answer)
  self.assertIn('uses(Java, Bytecode)',answer)
  self.assertNotIn('Forward chaining',answer)
  self.assertNotIn('Expected output',answer)
 def test_interview_preparation_topic(self):
  d=DialogueManager();result=d.respond('Explain interview preparation')
  self.assertEqual(result['topic'],'interview preparation')
  self.assertIn('includes(Interview_Preparation, Technical_Interview)',result['answer'])
  self.assertIn('technical interview skills',result['answer'])
 def test_clear(self):
  d=DialogueManager();d.respond('What is Java?');d.clear();self.assertIsNone(d.context['current_topic'])
if __name__=='__main__':unittest.main()
