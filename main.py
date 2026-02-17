import asyncio
import argparse
import os
from dotenv import load_dotenv
from agent.core import BrowserAgent

# Load environment variables
load_dotenv()

async def main():
    parser = argparse.ArgumentParser(description="Browser Agent powered by browser-use")
    parser.add_argument("command", choices=["task", "learn"], help="Command to execute")
    parser.add_argument("--url", help="URL for learning phase", required=False)
    parser.add_argument("--instruction", help="Instruction for task execution", required=False)
    parser.add_argument("--provider", choices=["openai", "google"], default="openai", help="LLM Provider")
    parser.add_argument("--model", help="Model name (e.g., gpt-4o, gemini-2.0-flash-exp)", default="gpt-5-mini")
    parser.add_argument("--chrome-path", help="Path to Chrome executable for Real Browser mode", default=os.getenv("CHROME_PATH"), required=False)

    args = parser.parse_args()

    # Check for API Key based on provider
    if args.provider == "openai" and not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY is not set. Please set it in .env file.")
        return
    if args.provider == "google" and not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY is not set. Please set it in .env file.")
        return

    agent = BrowserAgent(provider=args.provider, model_name=args.model, chrome_instance_path=args.chrome_path)

    if args.command == "learn":
        if not args.url:
            print("Error: --url is required for 'learn' command")
            return
        print(f"Learning page pattern for {args.url}...")
        result = await agent.learn_page(args.url)
        print("Learning Complete.")
        print(result)

    elif args.command == "task":
        if not args.instruction:
            print("Error: --instruction is required for 'task' command")
            return
        print(f"Executing task: {args.instruction}")
        result = await agent.run_task(args.instruction)
        print("Task Complete.")
        print(f"Artifacts saved to: {result.get('artifact_path')}")
        if result.get('gif_path'):
            print(f"Recording saved to: {result.get('gif_path')}")
        # print("History:", result.get('history')) # Optional verbose output

    elif args.command == "learn":
        if not args.url:
            print("Error: --url is required for 'learn' command")
            return
        print(f"Learning page pattern for {args.url}...")
        result = await agent.learn_page(args.url)
        print("Learning Complete.")
        print(f"Artifacts saved to: {result.get('artifact_path')}")
        if result.get('gif_path'):
             print(f"Recording saved to: {result.get('gif_path')}")

if __name__ == "__main__":
    asyncio.run(main())
