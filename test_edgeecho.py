# test_edgeecho.py
"""
Tests for edge-echo module.
"""

import unittest
from edgeecho import edge-echo

class Testedge-echo(unittest.TestCase):
    """Test cases for edge-echo class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = edge-echo()
        self.assertIsInstance(instance, edge-echo)
        
    def test_run_method(self):
        """Test the run method."""
        instance = edge-echo()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
