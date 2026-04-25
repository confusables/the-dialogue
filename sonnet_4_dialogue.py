import anthropic
import json
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

MODEL = "claude-sonnet-4-20250514"
MAX_TURNS = 50
MAX_TOKENS = 1024
TEMPERATURE = 1

# Seed message to kick things off
seed = "Hi there! How are you doing?"

history_a = []
history_b = []
transcript = []

message = seed

# A "says" the seed — it's A's opening line, not a received message
reply_a = seed
history_a.append({"role": "assistant", "content": seed})

print(f"\n[A]: {seed}")
transcript.append({"turn": 0, "speaker": "A", "text": seed})

try:
    for turn in range(MAX_TURNS):
        print(f"\n{'='*60}")
        print(f"Turn {turn + 1}/{MAX_TURNS}")
        print(f"{'='*60}")

        # Instance B responds to A
        history_b.append({"role": "user", "content": reply_a})
        response_b = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            messages=history_b,
        )
        reply_b = response_b.content[0].text
        history_b.append({"role": "assistant", "content": reply_b})

        print(f"\n[B]: {reply_b}")
        transcript.append({"turn": turn + 1, "speaker": "B", "text": reply_b})

        # Instance A responds to B
        history_a.append({"role": "user", "content": reply_b})
        response_a = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            messages=history_a,
        )
        reply_a = response_a.content[0].text
        history_a.append({"role": "assistant", "content": reply_a})

        print(f"\n[A]: {reply_a}")
        transcript.append({"turn": turn + 1, "speaker": "A", "text": reply_a})

except KeyboardInterrupt:
    print(f"\n\nStopped early at turn {turn + 1}.")

# Save transcript (always runs, even after Ctrl+C)
filename = f"dialogue_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
with open(filename, "w") as f:
    json.dump(transcript, f, indent=2)

print(f"\n\nTranscript saved to {filename}")
