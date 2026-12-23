import unittest,app
class Tests(unittest.TestCase):
    def test_chain_bound_intent(self):
        self.assertEqual(app.intent(1,"0xaa","0xbb",15,2)["value"],"0xf")
        with self.assertRaises(ValueError):app.intent(0,"0xaa","0xbb",1,0)
        with self.assertRaises(ValueError):app.intent(1,"aa","0xbb",1,0)
if __name__=="__main__":unittest.main()
