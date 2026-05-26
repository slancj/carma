import datetime
import os
import requests
import time

_cache = {
    'weather': None,
    'weather_ts': 0,
}

# ── Weather ────────────────────────────────────────────────────────────────────

def get_weather():
    now = time.time()
    if _cache['weather'] and (now - _cache['weather_ts']) < 1800:
        return _cache['weather']
    try:
        r = requests.get("https://wttr.in/?format=3", timeout=3)
        if r.status_code == 200:
            _cache['weather'] = r.text.strip()
            _cache['weather_ts'] = now
            return _cache['weather']
    except Exception:
        pass
    return "Unknown"

# ── Main prompt builder ────────────────────────────────────────────────────────

def get_system_prompt():
    now = datetime.datetime.now()
    current_time_str = now.strftime("%A, %B %d, %Y %I:%M %p")

    base_dir = os.path.dirname(__file__)

    prompt_path = os.path.join(base_dir, "system_prompt.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        prompt_template = f.read()

    context_path = os.path.join(base_dir, "context.txt")
    try:
        with open(context_path, "r", encoding="utf-8") as f:
            context = f.read().strip()
    except FileNotFoundError:
        context = ""

    prompt = prompt_template.replace("{current_time_str}", current_time_str)

    if context:
        prompt += f"\n\n# Friend Group Context\n{context}"

    return prompt