# LiveKit Interrupt Handler — feature/livekit-interrupt-handler-HARMANXPAL

## Overview
This branch adds a middleware extension that improves interruption handling in
LiveKit conversational agents. The goal is to prevent false interruptions caused
by filler words (“uh”, “umm”, “hmm”, “haan”) while still reacting instantly to
meaningful user commands (“stop”, “wait”, “no”, etc.).

This middleware sits between LiveKit's ASR transcripts and the agent's TTS
control. It *does not* modify LiveKit’s built-in VAD.

---

## What Changed
- Added `interrupt_filter.py` which implements the new interruption-filter logic.
- Added `demo/main_integration_example.py` showing how to integrate the filter.
- Added unit tests in `tests/test_interrupt_filter.py`.
- Added this README to document the feature.

---

## Environment Variables

