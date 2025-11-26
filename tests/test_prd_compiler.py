import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestPRDCompiler(unittest.TestCase):
    def test_imports(self):
        import prd_compiler
        self.assertTrue(hasattr(prd_compiler, 'compile_prd'))

if __name__ == '__main__':
    unittest.main()
