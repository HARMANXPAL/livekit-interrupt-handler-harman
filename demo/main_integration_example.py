# demo/main_integration_example.py
import asyncio
from interrupt_filter import InterruptFilter

class MockAgent:
    """
    A simple mock agent that simulates speaking and stopping.
    Replace with your actual LiveKit Agent integration.
    """
    def __init__(self):
        self._speaking = False

    def is_speaking(self):
        return self._speaking

    async def stop_speaking(self):
        print("[Agent] STOPPED speaking.")
        self._speaking = False

    def start_speaking(self):
        print("[Agent] Started speaking...")
        self._speaking = True

    def process_user_input(self, text):
        print(f"[Agent] Received user input: {text}")


async def simulate():
    agent = MockAgent()
    f = InterruptFilter(agent)

    # Start speaking
    agent.start_speaking()

    print("\n--- Test 1: filler while agent is speaking ---")
    await f.handle_transcription("umm hmm", 0.9)

    print("\n--- Test 2: meaningful interruption ---")
    await f.handle_transcription("stop please", 0.9)

    print("\n--- Test 3: filler when agent is silent ---")
    agent._speaking = False
    result = await f.handle_transcription("umm", 0.9)
    if result == "normal":
        agent.process_user_input("umm")


if __name__ == "__main__":
    asyncio.run(simulate())
