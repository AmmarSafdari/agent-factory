import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

# Mocking the app.llm module behavior since I can't easily import it if dependencies aren't installed in THIS environment context
# (though they should be if I ran pip install).
# But better to try importing the actual file if possible.

try:
    from app.llm import chat

    print("Import successful")
except ImportError as e:
    print(f"Import failed: {e}")
    exit(1)


async def test():
    try:
        print("Testing chat...")
        # We need a key for this to work. If key is missing, it will fail.
        if not os.environ.get("GEMINI_API_KEY"):
            print("GEMINI_API_KEY not found in env")
            return

        msg, usage = await chat("You are a helper.", "Say hello.")
        print(f"Response: {msg}")
        print(f"Usage: {usage}")
    except Exception as e:
        print(f"Error during chat: {e}")


if __name__ == "__main__":
    asyncio.run(test())
