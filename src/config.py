import os
from dotenv import load_dotenv

# Load .env file, ensuring it overrides existing environment variables
load_dotenv(override=True)

# ── Discord Configuration ───────────────────────────────────────────────────
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
CHANNEL_ID = os.getenv('DISCORD_CHANNEL_ID')

# ── LLM Configuration ───────────────────────────────────────────────────────
# "Strong" model: Image-capable, multimodal (Gemini)
STRONG_MODEL = os.getenv('LLM_STRONG_MODEL')
_strong_key_env = os.getenv('LLM_STRONG_API_KEYS') or os.getenv('LL_STRONG_API_KEY') or os.getenv('LLM_STRONG_API_KEY') or ""
STRONG_MODEL_API_KEYS = [k.strip() for k in _strong_key_env.split(',') if k.strip()]

# "Weak" model: Fast, text-only (Groq)
WEAK_MODEL = os.getenv('LLM_WEAK_MODEL')
_weak_key_env = os.getenv('LLM_WEAK_API_KEYS') or os.getenv('LLM_WEAK_API_KEY') or ""
WEAK_MODEL_API_KEYS = [k.strip() for k in _weak_key_env.split(',') if k.strip()]
# Fallback if primary is rate-limited (legacy support)
_weak_key_2 = os.getenv('LLM_WEAK_API_KEY_2')
if _weak_key_2 and _weak_key_2.strip() not in WEAK_MODEL_API_KEYS:
    WEAK_MODEL_API_KEYS.append(_weak_key_2.strip())

# ── Behavior & Timing Settings ──────────────────────────────────────────────
DISTRACTION_CHANCE = 0.15
DISTRACTION_TIME_RANGE = (0.5, 1.5)
TYPING_SPEED_RANGE = (0.04, 0.08)
BURST_THINKING_RANGE = (0.2, 0.8)
MAX_TYPING_DELAY = 4.0
REACTION_JITTER_RANGE = (0.85, 1.15)

# Random initial reply delay range in milliseconds.
# When the LLM returns delay_ms=0, a random value in this range is used instead.
# Simulates the time it takes Ayush to notice and start typing a reply.
REPLY_DELAY_RANGE_MS = (2_000, 8_000)

# Delay before sending a GIF after text bursts (seconds).
GIF_SEND_DELAY_RANGE = (1.0, 2.0)

# Delay after bot comes online before doing the startup channel check (seconds).
STARTUP_CHECK_DELAY_RANGE = (3.0, 8.0)

# Delay after receiving a new message before processing it (seconds).
# Simulates the time it takes Ayush to notice a message and open Discord.
MESSAGE_PROCESSING_DELAY_RANGE = (8.0, 16.0)

# How many past messages the bot retrieves for context
MESSAGE_HISTORY_LIMIT = int(os.getenv('MESSAGE_HISTORY_LIMIT', '15'))

