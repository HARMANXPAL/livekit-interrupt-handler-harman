# interrupt_filter.py
import os
import logging

class InterruptFilter:
    """
    A middleware layer that filters out filler words during agent speech
    while allowing meaningful interruptions. This class works on top of the
    existing LiveKit VAD logic without modifying any internal SDK behavior.
    """

    def __init__(self, agent_ref):
        self.agent = agent_ref
        self.logger = logging.getLogger("InterruptFilter")

        # Read ignored filler words dynamically from ENV
        words = os.getenv("IGNORED_WORDS", "uh,umm,hmm,haan")
        self.ignored_words = set(w.strip().lower() for w in words.split(","))

        # Low-confidence noise threshold
        self.confidence_threshold = float(os.getenv("ASR_CONF_THRESH", 0.40))

    def is_filler_only(self, text: str):
        """Returns True if every token is a filler word."""
        if not text.strip():
            return True
        tokens = text.lower().split()
        return all(word in self.ignored_words for word in tokens)

    def has_meaningful_speech(self, text: str):
        """Detects if there's any non-filler word."""
        tokens = text.lower().split()
        return any(word not in self.ignored_words for word in tokens)

    async def handle_transcription(self, text: str, confidence: float):
        """
        Main decision-making logic. Called whenever ASR produces a transcript.
        """

        agent_speaking = self.agent.is_speaking()

        # 1. Ignore very low-confidence noise
        if confidence < self.confidence_threshold:
            self.logger.debug(f"Ignored low-confidence noise: '{text}'")
            return "ignored_noise"

        # 2. Agent is speaking → apply filler filtering rules
        if agent_speaking:
            if self.is_filler_only(text):
                self.logger.info(f"Ignored filler while agent speaking: '{text}'")
                return "ignored_filler"

            if self.has_meaningful_speech(text):
                self.logger.info(f"Valid interruption detected: '{text}'")
                await self.agent.stop_speaking()
                return "interrupted"

        # 3. Agent is silent → treat everything normally
        self.logger.info(f"Forwarding normal user speech: '{text}'")
        return "normal"
