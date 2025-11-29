import unittest
from unittest.mock import MagicMock
from src.agents.evaluator import EvaluatorAgent

class TestEvaluatorAgent(unittest.TestCase):
    def setUp(self):
        self.mock_llm = MagicMock()
        self.agent = EvaluatorAgent(self.mock_llm)

    def test_evaluate(self):
        insights = [{"hypothesis": "Test", "confidence": 0.9}]
        creatives = {"recommendations": []}
        
        self.mock_llm.generate.return_value = "# Final Report\n\nLooks good."
        
        report = self.agent.evaluate(insights, creatives)
        
        self.assertIn("# Final Report", report)
        self.mock_llm.generate.assert_called_once()

if __name__ == '__main__':
    unittest.main()
