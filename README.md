# Browser Agent

This project implements an intelligent browser agent using the `browser-use` library. The agent can learn from page patterns, execute tasks based on natural language instructions, and automatically record its actions.

## Features

-   **Learn Mode**: Analyzes a given URL to understand its structure and user flow.
-   **Task Mode**: Executes a specific task on a browser.
-   **Multi-Provider Support**: Works with OpenAI (GPT-4o) and Google Gemini models.
-   **Manual Session Takeover**: Can connect to an existing Chrome instance to perform tasks on authenticated sessions.
-   **Recording**: Automatically generates GIFs of the agent's actions (saved in `artifacts/`).

## Setup

1.  **Create and Activate Virtual Environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    playwright install
    ```

3.  **Environment Configuration**:
    Copy `.env.example` to `.env` and set your API keys:
    ```bash
    cp .env.example .env
    # Edit .env and add your OPENAI_API_KEY and/or GOOGLE_API_KEY
    # Optionally set CHROME_PATH for Real Browser Mode
    ```

## Usage

### Learning a Page
To analyze a page and get a summary of its structure:
```bash
python main.py learn --url "https://news.ycombinator.com"
```

### Executing a Task
To perform a specific task using the default OpenAI model:
```bash
python main.py task --instruction "Go to google.com and search for 'browser-use python library'"
```

### Using Google Gemini
To use Google's Gemini model (e.g., `gemini-2.0-flash-exp`):
```bash
python main.py task --provider google --model gemini-2.0-flash-exp --instruction "Go to google.com"
```

### Real Browser Mode (Recommended)
To run the agent with a real browser window visible, enabling you to use your existing profile (cookies, saved logins, etc.):

1.  **Configure `.env`**:
    Update your `.env` file with your Chrome paths:
    ```ini
    CHROME_PATH=/Applications/Google Chrome.app/Contents/MacOS/Google Chrome
    CHROME_USER_DATA=/Users/yourname/Library/Application Support/Google/Chrome
    CHROME_PROFILE=Default
    ```

2.  **Run the Agent**:
    ```bash
    python main.py task --instruction "Go to google.com"
    ```

### Headless Mode (Default)
If you don't provide Chrome paths, the agent will launch a new headless browser instance:
```bash
python main.py task --instruction "Go to google.com"
```

## Project Structure

-   `agent/core.py`: Core `BrowserAgent` logic wrapping `browser-use`.
-   `main.py`: CLI entry point.
-   `tests/`: Unit tests.
-   `artifacts/`: Execution logs and recordings.