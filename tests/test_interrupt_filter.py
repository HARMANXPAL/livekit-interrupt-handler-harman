import asyncio
from interrupt_filter import InterruptFilter

class DummyAgent:
    """A minimal mock of a LiveKit agent for testing."""
    def __init__(self):
        self._speaking = True
        self.stopped = False

    def is_speaking(self):
        return self._speaking

    async def stop_speaking(self):
        self.stopped = True

    def set_speaking(self, val):
        self._speaking = val


def test_filler_detection():
    agent = DummyAgent()
    f = InterruptFilter(agent)

    assert f.is_filler_only("umm hmm") is True
    assert f.is_filler_only("umm stop") is False
    assert f.has_meaningful_speech("umm stop") is True


def test_interrupt_on_meaningful_speech():
    async def run():
        agent = DummyAgent()
        f = InterruptFilter(agent)
        result = await f.handle_transcription("stop now", 0.9)
        assert result == "interrupted"
        assert agent.stopped

    asyncio.run(run())


def test_ignore_low_confidence():
    async def run():
        agent = DummyAgent()
        f = InterruptFilter(agent)
        result = await f.handle_transcription("random noise", 0.1)
        assert result == "ignored_noise"

    asyncio.run(run())
