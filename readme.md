# LiveKit Interrupt Handler — `feature/livekit-interrupt-handler-HARMANXPAL`

A real-time middleware extension that improves interruption handling in LiveKit conversational agents.  
This module prevents **false interruptions** caused by filler sounds (like *“uh”, “umm”, “hmm”, “haan”*) while ensuring the agent still instantly reacts to **real user commands** such as *“stop”*, *“wait”*, or *“no”*.

✔ No modifications to LiveKit’s built-in VAD  
✔ Language-agnostic  
✔ Real-time safe  
✔ Drop-in middleware

---

## 🚀 Overview

LiveKit’s VAD pauses TTS whenever user speech is detected.  
However, humans frequently produce filler sounds that *should not* stop the agent.

This interrupt handler adds an intelligent filtering layer:

### ✔ When the agent **is speaking**
- Filler-only speech → **ignored**
- Low-confidence murmurs → **ignored**
- Mixed commands (e.g., “umm okay stop”) → **accepted**
- Genuine speech (“wait”, “stop talking”) → **accepted**

### ✔ When the agent **is not speaking**
Everything—including fillers—is considered valid user speech.

This creates a **smooth, natural, conversational flow** without unnecessary TTS cutoffs.

---

## 📂 File Structure (in this feature branch)

livekit-agents/
│
├── interrupt_filter.py # Core interruption filter logic
├── demo/
│ └── main_integration_example.py # Example: how to integrate into an agent
├── tests/
│ └── test_interrupt_filter.py # Unit tests for the filter
└── README.md # Project documentation

yaml
Copy code

---

## 🧠 How It Works (Logic Summary)

The filter receives transcription events:

text + ASR confidence + agent_is_speaking

yaml
Copy code

It then runs:

1. Normalize text → tokenize  
2. If agent **is speaking**:
   - If confidence < threshold → ignore
   - If all tokens ∈ ignored_words → ignore
   - Else → valid interruption → stop TTS
3. If agent **is not speaking**:
   - Treat everything as valid speech

This ensures **real interruptions get through**, fillers do not.

---

## 🔧 What Was Implemented

### **1️⃣ interrupt_filter.py**
- Filler-word detection
- Confidence-based murmur filtering
- Thread-safe async implementation
- Callback for valid interruptions
- Supports runtime updates via `update_ignored_words()`
- Pure middleware → does NOT modify VAD

### **2️⃣ demo/main_integration_example.py**
- Example of wiring the filter into a LiveKit agent
- Demonstrates stopping TTS on real interruptions
- Demonstrates ignoring fillers while speaking

### **3️⃣ tests/test_interrupt_filter.py**
- Tests filler-only inputs  
- Tests mixed filler + command  
- Tests low-confidence murmurs  
- Tests speech while agent quiet  

### **4️⃣ README.md**
- Full documentation of the feature

---

## ⚙️ Environment Variables

| Variable | Purpose | Default |
|---------|----------|---------|
| `IGNORED_WORDS` | Comma-separated filler words | `uh,umm,hmm,haan` |
| `ASR_CONF_THRESHOLD` | Minimum ASR confidence | `0.6` |

#### Example:

```bash
export IGNORED_WORDS="uh,umm,hmm,haan,er,ah"
export ASR_CONF_THRESHOLD=0.55
