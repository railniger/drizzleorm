# test_drizzleorm.py
"""
Tests for drizzleorm module.
"""

import unittest
from drizzleorm import drizzleorm

class Testdrizzleorm(unittest.TestCase):
    """Test cases for drizzleorm class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = drizzleorm()
        self.assertIsInstance(instance, drizzleorm)
        
    def test_run_method(self):
        """Test the run method."""
        instance = drizzleorm()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
