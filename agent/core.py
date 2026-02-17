import os
import asyncio
from typing import Optional, List, Dict, Any
from browser_use import Agent, Browser
from browser_use.llm import ChatGoogle, ChatOpenAI

class CustomBrowser(Browser):
    async def _navigate_and_wait(self, url: str, target_id: str, timeout: float | None = None) -> None:
        """Override navigation to increase default timeout"""
        if timeout is None:
            timeout = 15.0 # Increase default timeout to 10s (must be < 15s handler limit)
        await super()._navigate_and_wait(url, target_id, timeout)

class BrowserAgent:
    def __init__(self, provider: str = "openai", model_name: str = "gpt-5-mini", headless: bool = False, record_video: bool = True, chrome_instance_path: Optional[str] = None):
        self.headless = headless
        self.record_video = record_video
        self.chrome_instance_path = chrome_instance_path
        self.browser = None

        # Initialize browser with executable path and user data if available
        # This allows connecting to an existing user profile
        user_data_dir = os.getenv('CHROME_USER_DATA')
        profile_directory = os.getenv('CHROME_PROFILE')
        exe_path = self.chrome_instance_path or os.getenv('CHROME_PATH')

        if exe_path:
             self.browser = CustomBrowser(
                 executable_path=exe_path,
                 user_data_dir=user_data_dir,
                 profile_directory=profile_directory,
             )

        if provider == "google":
            api_key = os.getenv('GOOGLE_API_KEY')
            if not api_key:
                raise ValueError('GOOGLE_API_KEY is not set')
            self.llm = ChatGoogle(model=model_name, api_key=api_key)
        else:
            self.llm = ChatOpenAI(model=model_name)


    async def initialize(self):
        """Initialize the browser with specific configuration"""
        pass

    async def run_task(self, task: str):
        """Execute a natural language task"""

        # Create artifacts directory if not exists
        os.makedirs("artifacts", exist_ok=True)

        # Generate unique filename for history
        import uuid
        task_id = uuid.uuid4().hex[:8]
        history_file = f"artifacts/{task_id}.json"
        save_path = os.path.abspath(history_file)

        agent = Agent(
            task=task,
            llm=self.llm,
            generate_gif=True,
            save_conversation_path=save_path,
            browser=self.browser
        )

        # execution
        history = await agent.run()

        # Determine GIF path if generated
        gif_path = f"agent_history.gif" # Default or derived from save_path
        if os.path.exists(gif_path):
             # Rename or move to artifacts
             new_gif_path = f"artifacts/{task_id}.gif"
             os.rename(gif_path, new_gif_path)
             gif_path = new_gif_path

        return {
            "history": history,
            "artifact_path": save_path,
            "gif_path": gif_path if os.path.exists(gif_path) else None
        }

    async def learn_page(self, url: str) -> str:
        """
        Visit a URL and analyze the page pattern.
        """
        task = f"Navigate to {url}. Analyze the page structure, identify key interactive elements (buttons, forms, navigation), and summarize the typical user flow for this page. Do not submit any forms or change state."
        result = await self.run_task(task)

        # We can extract the summary from the last agent step's thought or result
        # Typically history object contains steps.
        # For now, return the result object
        return result
