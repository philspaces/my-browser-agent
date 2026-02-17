import unittest
from unittest.mock import MagicMock, patch, AsyncMock
import asyncio
import os
from agent.core import BrowserAgent

class TestBrowserAgent(unittest.IsolatedAsyncioTestCase):
    @patch('agent.core.ChatOpenAI')
    @patch('agent.core.Agent')
    async def test_run_task(self, mock_agent_cls, mock_llm):
        # Setup mocks
        mock_agent_instance = MagicMock()
        mock_agent_cls.return_value = mock_agent_instance

        # Mock async run method properly
        mock_agent_instance.run = AsyncMock(return_value="Task History")

        agent = BrowserAgent()

        # Run async test
        result = await agent.run_task("Test task")

        self.assertIsNotNone(result)
        self.assertEqual(result['history'], "Task History")
        self.assertTrue('artifact_path' in result)

    @patch('agent.core.ChatOpenAI')
    @patch('agent.core.Agent')
    async def test_learn_page(self, mock_agent_cls, mock_llm):
        # Setup mocks
        mock_agent_instance = MagicMock()
        mock_agent_cls.return_value = mock_agent_instance

        # Mock async run method
        mock_agent_instance.run = AsyncMock(return_value="Task History")

        agent = BrowserAgent()

        # Run async test
        result = await agent.learn_page("http://example.com")

        self.assertIsNotNone(result)
        mock_agent_cls.assert_called()

    @patch('agent.core.ChatGoogle')
    def test_init_google_provider(self, mock_chat_google):
        # Set dummy env var
        with patch.dict(os.environ, {'GOOGLE_API_KEY': 'dummy'}):
            agent = BrowserAgent(provider="google", model_name="gemini-pro")
            mock_chat_google.assert_called_with(model="gemini-pro", api_key="dummy")
            self.assertIsNotNone(agent.llm)

    @patch('agent.core.BrowserSession')
    @patch('agent.core.ChatOpenAI')
    def test_init_with_cdp_url(self, mock_chat_openai, mock_browser_session):
        cdp_url = "http://localhost:9222"
        agent = BrowserAgent(cdp_url=cdp_url)
        mock_browser_session.assert_called_with(cdp_url=cdp_url)
        self.assertIsNotNone(agent.browser_session)

if __name__ == '__main__':
    unittest.main()
