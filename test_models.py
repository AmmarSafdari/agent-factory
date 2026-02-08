import os
import asyncio
from dotenv import load_dotenv
from google import genai

load_dotenv()


async def list_models():
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    try:
        # Check if list_models exists and is async or sync
        # In new SDK it might be client.models.list()
        print("Listing models...")
        # SDK v1 structure is usually client.models.list()
        # but let's check attributes if unsure
        if hasattr(client, "models"):
            # It returns a pager, iterate it
            pager = await client.aio.models.list()
            async for model in pager:
                print(model.name)

    except Exception as e:
        print(f"Error listing models: {e}")


if __name__ == "__main__":
    asyncio.run(list_models())
