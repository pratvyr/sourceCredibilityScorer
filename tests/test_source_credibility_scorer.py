import unittest
from source_credibility_scorer import *
class T(unittest.TestCase):
 def test_gov_beats_sponsored(self):
  self.assertGreater(score_source(SOURCES[2])["score"],score_source(SOURCES[1])["score"])
 def test_sponsored_flag(self): self.assertIn("sponsored content",score_source(SOURCES[1])["flags"])
 def test_score_bounds(self):
  for s in SOURCES: self.assertTrue(0<=score_source(s)["score"]<=100)
 def test_missing_url(self): self.assertRaises(ValueError,score_source,{})
 def test_recency_helps(self):
  new=score_source({"url":"https://x.org/a","year":2026})["score"]
  old=score_source({"url":"https://x.org/a","year":2010})["score"]
  self.assertGreater(new,old)
 def test_author_helps(self):
  a=score_source({"url":"https://x.org/a","year":2026,"author":"Z"})["score"]
  b=score_source({"url":"https://x.org/a","year":2026})["score"]
  self.assertGreater(a,b)
 def test_grade(self): self.assertIn(score_source(SOURCES[0])["grade"],["high","medium","low"])
if __name__=="__main__": unittest.main()
