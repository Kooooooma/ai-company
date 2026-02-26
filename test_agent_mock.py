import unittest
from unittest.mock import MagicMock, patch
import os
import sys

# Set dummy env vars
os.environ["OPENAI_API_KEY"] = "test_key"
os.environ["TELEGRAM_BOT_TOKEN"] = "test_token"

class TestAgentLogic(unittest.TestCase):

    def test_tools(self):
        from tools import multiply, get_weather
        # Test multiply
        self.assertEqual(multiply.invoke({"a": 2, "b": 3}), 6)

        # get_weather
        self.assertIn("sunny", get_weather.invoke({"city": "London"}))

    @patch('langchain_openai.ChatOpenAI')
    @patch('langgraph.prebuilt.create_react_agent')
    def test_agent_setup(self, mock_create, mock_llm):
        # We need to reload agent to ensure it uses the mocked classes if it was already imported
        import agent
        import importlib
        importlib.reload(agent)

        # Verify ChatOpenAI was initialized
        mock_llm.assert_called()
        # Verify create_react_agent was called
        mock_create.assert_called()

    @patch('agent.graph')
    def test_process_message_success(self, mock_graph):
        import agent

        # Mock the return value of graph.invoke
        # It returns a state, which is a dict with "messages"
        mock_message = MagicMock()
        mock_message.content = "Test response"
        mock_graph.invoke.return_value = {"messages": [mock_message]}

        response = agent.process_message("Hello")
        self.assertEqual(response, "Test response")

    @patch('agent.graph')
    def test_process_message_failure(self, mock_graph):
        import agent

        mock_graph.invoke.side_effect = Exception("Graph error")

        response = agent.process_message("Hello")
        self.assertTrue(response.startswith("Error processing message"))

if __name__ == '__main__':
    unittest.main()
